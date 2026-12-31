#!/usr/bin/env bash
# 向 qk-show-me-your-work 决策轨迹日志（TSV）追加规范的一行。
# 用法：log.sh <logfile> <阶段> <决策> <原因> <证据> <结果>
set -euo pipefail

if [ "$#" -ne 6 ]; then
	printf 'usage: log.sh <logfile> <阶段> <决策> <原因> <证据> <结果>\n' >&2
	exit 1
fi

logfile="$1"
shift

logdir="$(dirname "$logfile")"
if [ -n "$logdir" ] && [ "$logdir" != "." ] && [ ! -d "$logdir" ]; then
	mkdir -p "$logdir"
fi

if [ ! -s "$logfile" ]; then
	printf '时间\t阶段\t决策\t原因\t证据\t结果\n' >> "$logfile"
fi

ts="$(date +%Y-%m-%dT%H:%M:%S%z)"

clean() {
	local v
	v=$(printf '%s' "$1" | tr '\t\n\r' '   ')
	case "$v" in
		=*|+*|-*|@*) printf "'%s" "$v" ;;
		*) printf '%s' "$v" ;;
	esac
}

printf '%s\t%s\t%s\t%s\t%s\t%s\n' \
	"$ts" "$(clean "$1")" "$(clean "$2")" "$(clean "$3")" "$(clean "$4")" "$(clean "$5")" \
	>> "$logfile"
