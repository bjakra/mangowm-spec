#!/usr/bin/env bash
# Bump mangowm.spec to the latest upstream mango release, if there is a newer one.
# Usage: scripts/check-upstream.sh [--no-build]
# Writes "updated=true|false" and "version=<ver>" to $GITHUB_OUTPUT when set.
set -euo pipefail

SPEC=mangowm.spec
UPSTREAM=mangowm/mango
USERSTRING=${BUMP_USER:-"mangowm-bot <noreply@example.org>"}

out() { [ -n "${GITHUB_OUTPUT:-}" ] && echo "$1" >> "$GITHUB_OUTPUT"; echo "$1"; }

auth=()
[ -n "${GITHUB_TOKEN:-}" ] && auth=(-H "Authorization: Bearer $GITHUB_TOKEN")

latest=$(curl -fsSL "${auth[@]}" "https://api.github.com/repos/$UPSTREAM/releases/latest" | jq -r .tag_name)
latest=${latest#v}
current=$(rpmspec -q --srpm --qf '%{version}' "$SPEC")

if [ -z "$latest" ] || [ "$latest" = null ]; then
    echo "Could not read latest upstream release" >&2; exit 1
fi

# rpmdev-vercmp exit codes: 0 equal, 11 first newer, 12 second newer
set +e; rpmdev-vercmp "$latest" "$current" >/dev/null; cmp=$?; set -e
if [ "$cmp" -ne 11 ]; then
    echo "Up to date: spec $current, upstream $latest"
    out "updated=false"; exit 0
fi

echo "Updating $current -> $latest"
rpmdev-bumpspec -n "$latest" -c "Update to $latest" -u "$USERSTRING" "$SPEC"

# Make sure the new tarball exists and the spec still builds
spectool -g -C . "$SPEC"
if [ "${1:-}" != "--no-build" ]; then
    rpmbuild -ba --define "_sourcedir $PWD" --define "_topdir $PWD/.rpmbuild" "$SPEC"
fi
rm -f mango-*.tar.gz

out "updated=true"
out "version=$latest"
