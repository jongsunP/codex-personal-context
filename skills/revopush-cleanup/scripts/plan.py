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
    return {
        "keep": [
            {"label": label, "base": bases.get(label), **{k: versions[label][k] for k in fields}}
            for label in ordered if label in protected
        ],
        "candidates": [
            {"label": label, "appVersion": versions[label]["appVersion"], "base": bases.get(label)}
            for label in ordered if label not in protected
        ],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("--product", choices=PRODUCTS)
    parser.add_argument("--os", choices=PLATFORMS)
    parser.add_argument("--env", choices=ENVIRONMENTS)
    args = parser.parse_args()
    products = [args.product] if args.product else PRODUCTS
    platforms = [args.os] if args.os else PLATFORMS
    environments = [args.env] if args.env else ENVIRONMENTS
    failed = False
    for name, platform, env in product(products, platforms, environments):
        app = f"Dentlink-{name}-{platform}"
        try:
            result = subprocess.run(
                ["revopush", "deployment", "history", app, env, "--format", "json"],
                capture_output=True, text=True, check=True, timeout=30,
            )
            summary = plan(json.loads(result.stdout))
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
