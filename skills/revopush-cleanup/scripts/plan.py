"""Read-only RevoPush inventory and deletion order for Dentlink test deployments."""

import argparse
import json
import re
import subprocess
import sys
from itertools import product


PRODUCTS = ("Lab", "Office")
PLATFORMS = ("Android", "iOS")
ENVIRONMENTS = ("Development", "Staging")


def plan(history):
    if not isinstance(history, list) or len(history) >= 50:
        raise ValueError("전체 이력 확인 필요")
    versions = {}
    bases = {}
    for row in history:
        label = row["label"]
        if not re.fullmatch(r"v[1-9][0-9]*", label) or label in versions:
            raise ValueError("라벨 누락 또는 중복")
        if not row["appVersion"] or not row["packageHash"]:
            raise ValueError("대상 버전 또는 패키지 해시 누락")
        if not isinstance(row["isDisabled"], bool) or not isinstance(row["isMandatory"], bool):
            raise ValueError("활성·필수 상태 확인 필요")
        versions[label] = row
        base = row.get("basePackage")
        if base is not None:
            parent = base["label"]
            if not re.fullmatch(r"v[1-9][0-9]*", parent) or int(parent[1:]) >= int(label[1:]):
                raise ValueError("기반 릴리스 순서 확인 필요")
            bases[label] = parent
    if not versions:
        return {"keep": [], "candidates": []}
    if not set(bases.values()).issubset(versions):
        raise ValueError("기반 릴리스가 이력에 없음")

    # RevoPush labels increase within each deployment. Dependents precede bases.
    ordered = sorted(versions, key=lambda label: int(label[1:]), reverse=True)
    # A newer upload can still be disabled or only partially rolled out.
    protected = {ordered[0]}
    for label in ordered:
        row = versions[label]
        if not row["isDisabled"]:
            protected.add(label)
            if row["rollout"] in (None, 100):
                break
    else:
        raise ValueError("전체 배포 중인 활성본 확인 필요")
    for label in ordered:
        if label in protected and label in bases:
            protected.add(bases[label])
    fields = ("appVersion", "packageHash", "isDisabled", "isMandatory", "rollout")
    summary = {"keep": [], "candidates": []}
    for label in ordered:
        group = "keep" if label in protected else "candidates"
        summary[group].append({
            "label": label, "base": bases.get(label), **{k: versions[label][k] for k in fields}
        })
    return summary


def cli(*args):
    return subprocess.run(
        ["revopush", *args], capture_output=True, text=True, check=True, timeout=30,
    ).stdout


def check_owner(apps, visible_email=None):
    # Compare a visible work account locally. Never return the CLI identity or key.
    identity = cli("whoami").strip()
    match = re.fullmatch(r"([^\s@]+@[^\s@]+)\s+\(Google\)", identity)
    if not match or (visible_email is not None and
                     visible_email.strip().casefold() != match[1].casefold()):
        return False
    owned = set()
    for app in json.loads(cli("app", "list", "--format", "json")):
        if app["name"] not in apps:
            continue
        for email, account in app["collaborators"].items():
            if (account.get("isCurrentAccount") is True and account.get("permission") == "Owner"
                    and email.casefold() == match[1].casefold()):
                owned.add(app["name"])
    return owned == apps


def compare(previous, current):
    if previous.get("keep") != current["keep"]:
        raise ValueError("보존 대상 변경 또는 이전 조회 실패")
    before = {r["label"]: r for r in previous["candidates"]}
    if len(before) != len(previous["candidates"]) or any(
        before.get(r["label"]) != r for r in current["candidates"]
    ):
        raise ValueError("삭제 후보 추가 또는 변경")
    remaining = {r["label"] for r in current["candidates"]}
    return [label for label in before if label not in remaining]


def main():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("--product", choices=PRODUCTS)
    parser.add_argument("--os", choices=PLATFORMS)
    parser.add_argument("--env", choices=ENVIRONMENTS)
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--check-owner", action="store_true", help="Check CLI Google ownership only")
    modes.add_argument("--match-owner", action="store_true", help="Compare visible Google email on stdin")
    modes.add_argument("--resume", action="store_true", help="Compare with prior JSON lines on stdin")
    args = parser.parse_args()
    products = [args.product] if args.product else PRODUCTS
    platforms = [args.os] if args.os else PLATFORMS
    environments = [args.env] if args.env else ENVIRONMENTS
    apps = [f"Dentlink-{name}-{platform}" for name, platform in product(products, platforms)]
    if args.check_owner or args.match_owner:
        try:
            matched = check_owner(set(apps), sys.stdin.readline() if args.match_owner else None)
        except (OSError, subprocess.SubprocessError, KeyError, TypeError, ValueError, AttributeError):
            matched = False
        print(json.dumps({"googleOwnerVerified": matched}))
        return int(not matched)
    scope = list(product(apps, environments))
    if args.resume:
        try:
            snapshots = [json.loads(line) for line in sys.stdin if line.strip()]
            prior = {(row["app"], row["environment"]): row for row in snapshots}
            if len(prior) != len(snapshots) or set(prior) != set(scope):
                raise ValueError
        except (ValueError, KeyError, TypeError):
            parser.error("재개할 조회 결과와 요청 범위 확인 필요")
    failed = False
    for app, env in scope:
        try:
            summary = plan(json.loads(cli("deployment", "history", app, env, "--format", "json")))
            if args.resume:
                summary["absent"] = compare(prior[app, env], summary)
        except (OSError, subprocess.SubprocessError):
            summary = {"skip": "CLI 실행·인증·조회 상태 확인 필요"}
        except (KeyError, TypeError, json.JSONDecodeError):
            summary = {"skip": "이력 응답 형식 확인 필요"}
        except ValueError as error:
            summary = {"skip": str(error)}
        failed |= "skip" in summary
        print(json.dumps({"app": app, "environment": env, **summary}, ensure_ascii=False))
    return int(failed)


if __name__ == "__main__":
    sys.exit(main())
