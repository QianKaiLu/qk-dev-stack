#!/usr/bin/env bash
# 将 qk-dev-stack/skills/* 幂等软链到指定的全局或项目 skills 目录，不覆盖非本仓同名项。
# 用法：
#   link-skills.sh [--dry-run] <target_dir>...
#   link-skills.sh --unlink [--dry-run] <target_dir>...
set -euo pipefail

dry_run=0
unlink_mode=0
targets=()

for arg in "$@"; do
	case "$arg" in
		--dry-run) dry_run=1 ;;
		--unlink) unlink_mode=1 ;;
		-h|--help)
			printf 'usage: link-skills.sh [--unlink] [--dry-run] <target_dir>...\n'
			exit 0
			;;
		*) targets+=("$arg") ;;
	esac
done

if [ "${#targets[@]}" -eq 0 ]; then
	printf 'usage: link-skills.sh [--unlink] [--dry-run] <target_dir>...\n' >&2
	exit 1
fi

script_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
skills_root="$(cd "$script_dir/../.." && pwd)"

for target_dir in "${targets[@]}"; do
	target_dir="${target_dir/#\~/$HOME}"
	if [ "$unlink_mode" -eq 0 ] && [ ! -d "$target_dir" ]; then
		if [ "$dry_run" -eq 1 ]; then
			printf '[dry-run] mkdir -p %s\n' "$target_dir"
		else
			mkdir -p "$target_dir"
		fi
	fi

	linked=0
	skipped=0
	conflicts=0
	removed=0

	for src in "$skills_root"/qk-*; do
		[ -d "$src" ] || continue
		name="$(basename "$src")"
		dst="$target_dir/$name"

		if [ "$unlink_mode" -eq 1 ]; then
			if [ -L "$dst" ] && [ "$(readlink "$dst")" = "$src" ]; then
				if [ "$dry_run" -eq 1 ]; then
					printf '[dry-run] rm %s\n' "$dst"
				else
					rm "$dst"
				fi
				removed=$((removed + 1))
			fi
			continue
		fi

		if [ -L "$dst" ]; then
			cur="$(readlink "$dst")"
			if [ "$cur" = "$src" ]; then
				skipped=$((skipped + 1))
				continue
			fi
			printf '[conflict] %s -> %s (not managed by qk-dev-stack, skipped)\n' "$dst" "$cur"
			conflicts=$((conflicts + 1))
			continue
		fi

		if [ -e "$dst" ]; then
			printf '[conflict] %s already exists (non-symlink, skipped)\n' "$dst"
			conflicts=$((conflicts + 1))
			continue
		fi

		if [ "$dry_run" -eq 1 ]; then
			printf '[dry-run] ln -s %s %s\n' "$src" "$dst"
		else
			ln -s "$src" "$dst"
		fi
		linked=$((linked + 1))
	done

	if [ "$unlink_mode" -eq 1 ]; then
		printf '%s: removed=%d (dry_run=%d)\n' "$target_dir" "$removed" "$dry_run"
	else
		printf '%s: linked=%d already_linked=%d conflicts=%d (dry_run=%d)\n' \
			"$target_dir" "$linked" "$skipped" "$conflicts" "$dry_run"
	fi
done
