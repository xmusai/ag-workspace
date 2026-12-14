#!/usr/bin/env bash
# Install or update the AgroCheck workspace.
#
#   curl -fsSL https://raw.githubusercontent.com/xmusai/agrocheck-workspace/main/install.sh | bash
#
# Run the same command again to update. The workspace goes to ~/AgroCheck/agrocheck-workspace;
# set AGROCHECK_DIR to choose another folder:
#
#   curl -fsSL https://raw.githubusercontent.com/xmusai/agrocheck-workspace/main/install.sh | AGROCHECK_DIR=~/work/agrocheck bash
#
# Client and company data (07-Clients, 08-Companies, leads) is never in the repo: it stays on
# each computer, and updating never touches it.
set -euo pipefail

REPO="https://github.com/xmusai/agrocheck-workspace.git"
DIR="${AGROCHECK_DIR:-$HOME/AgroCheck/agrocheck-workspace}"

say()  { printf '\033[1;32m==>\033[0m %s\n' "$*"; }
warn() { printf '\033[1;33m!!\033[0m  %s\n' "$*"; }
fail() { printf '\033[1;31mxx\033[0m  %s\n' "$*" >&2; exit 1; }

command -v git >/dev/null 2>&1 || fail "git is missing. On a Mac run: xcode-select --install"

if [ -d "$DIR/.git" ]; then
  say "Updating $DIR"
  git -C "$DIR" pull --rebase --autostash
elif [ -e "$DIR" ] && [ -n "$(ls -A "$DIR" 2>/dev/null)" ]; then
  fail "$DIR exists and is not a git checkout. Move it away, or set AGROCHECK_DIR to another folder."
else
  say "Installing into $DIR"
  mkdir -p "$(dirname "$DIR")"
  git clone "$REPO" "$DIR"
fi

# Local-only folders for confidential work
mkdir -p "$DIR/07-Clients/_internal/cases" "$DIR/07-Clients/_internal/reference"

# Python: the index builder needs 3.8+, the credit report PDF needs reportlab
if command -v python3 >/dev/null 2>&1; then
  if python3 -c 'import sys; sys.exit(0 if sys.version_info >= (3, 8) else 1)'; then
    python3 "$DIR/06-Operations/tools/build_indexes.py" || warn "Index build reported a problem (see above)."
  else
    warn "python3 is older than 3.8: the index builder will not run."
  fi
  python3 -c 'import reportlab' 2>/dev/null \
    || warn "reportlab is missing (needed for credit report PDFs): python3 -m pip install --user reportlab"
else
  warn "python3 is missing: install it to build indexes and credit report PDFs."
fi

command -v claude >/dev/null 2>&1 \
  || warn "Claude Code is missing: see https://docs.claude.com/en/docs/claude-code"

if [ -f "$DIR/CLAUDE.local.md" ]; then
  say "Done. Start working with:  cd \"$DIR\" && claude"
else
  say "Done. Start Claude and introduce yourself:  cd \"$DIR\" && claude \"/onboarding\""
fi
