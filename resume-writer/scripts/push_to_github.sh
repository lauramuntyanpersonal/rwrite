#!/usr/bin/env bash
set -e

# Usage: ./push_to_github.sh "commit message" REMOTE_URL
MSG="$1"
REMOTE="$2"
if [ -z "$MSG" ]; then
  MSG="chore: auto commit"
fi
if [ -z "$REMOTE" ]; then
  echo "Provide remote URL as second argument or set GITHUB_REMOTE env var"
  REMOTE="$GITHUB_REMOTE"
fi

git add .
git commit -m "$MSG" || echo "No changes to commit"
if [ -n "$REMOTE" ]; then
  git remote remove origin 2>/dev/null || true
  git remote add origin "$REMOTE"
  git branch -M main
  git push -u origin main
else
  echo "No remote provided; commit created locally."
fi
