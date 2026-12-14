"""Enable branch Pages only for explicitly opted-in static sites."""
import argparse
import json
import subprocess
import sys


def api(route, *args, body=None):
    cmd = ["gh", "api", route, *args]
    if body:
        cmd += ["--method", "POST", "--input", "-"]
    return json.loads(subprocess.check_output(
        cmd, input=json.dumps(body) if body else None, text=True))


def eligible(repo):
    return (repo["owner"]["login"].lower() == "arysrc"
            and not any(repo[k] for k in ("private", "archived", "fork", "disabled", "has_pages"))
            and "arycodes-demo" in repo["topics"])


def main(apply):
    errors = 0
    for page in api("orgs/ArySrc/repos?per_page=100&type=public", "--paginate", "--slurp"):
        for repo in page:
            if not eligible(repo):
                continue
            name = repo["name"]
            base = "repos/ArySrc/" + name
            try:
                files = {f["name"] for f in api(base + "/contents") if f["type"] == "file"}
                if not {"index.html", ".nojekyll"} <= files or files & {"package.json", "CNAME"}:
                    print("Needs manual setup:", name)
                    continue
                current = api(base)
                if not eligible(current):
                    continue
                branch = current["default_branch"]
                if apply:
                    result = api(base + "/pages", body={"build_type": "legacy",
                                 "source": {"branch": branch, "path": "/"}})
                    print("Enabled", result["html_url"])
                else:
                    print("Would enable", name, branch)
            except (subprocess.CalledProcessError, KeyError, ValueError) as exc:
                print(name, exc, file=sys.stderr)
                errors += 1
    return int(errors > 0)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--apply", action="store_true")
    sys.exit(main(parser.parse_args().apply))
