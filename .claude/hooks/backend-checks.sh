#!/usr/bin/env bash
cd "$CLAUDE_PROJECT_DIR" || exit 1

fingerprint() {
    {
        git diff HEAD -- backend
        git ls-files -z --others --exclude-standard -- backend | xargs -0 -r sha256sum
    } | sha256sum
}

state_file="$(git rev-parse --git-dir 2>/dev/null)/claude-backend-checks" || exit 0
[ -z "$(git status --porcelain -- backend)" ] && exit 0

fp=$(fingerprint)
last=$(cat "$state_file" 2>/dev/null)
[ "$last" = "$fp" ] && exit 0

if [ "$(docker inspect -f '{{.State.Running}}' qwshortlink-backend 2>/dev/null)" != "true" ]; then
    [ "$last" = "down:$fp" ] && exit 0
    echo "down:$fp" > "$state_file"
    echo "Container qwshortlink-backend is not running, so ruff, mypy and the test suite could not run on the backend. Start the containers with 'docker compose -f docker-compose.dev.yml up --build -d' and try again." >&2
    exit 2
fi

status=0
if ! output=$(docker exec qwshortlink-backend ruff format --quiet 2>&1); then
    echo "ruff format failed:" >&2
    echo "$output" >&2
    status=2
fi
if ! output=$(docker exec qwshortlink-backend ruff check --output-format concise 2>&1); then
    echo "ruff check found problems in the backend (paths are relative to backend/). Fix each one, or add '# noqa: <CODE>' to the line if a fix isn't sensible:" >&2
    echo "$output" >&2
    status=2
fi
if ! output=$(docker exec qwshortlink-backend mypy . 2>&1); then
    echo "mypy found type errors in the backend (paths are relative to backend/). Fix each one with proper annotations, and use '# type: ignore[<code>]' only if a fix isn't sensible:" >&2
    echo "$output" >&2
    status=2
fi
if ! output=$(docker exec qwshortlink-backend pytest -q 2>&1); then
    echo "The backend test suite failed. Fix the failing tests:" >&2
    echo "$output" >&2
    status=2
fi

fingerprint > "$state_file"
exit $status
