#!/bin/zsh
# vjst-ojs: lấy dữ liệu OJS VJST (chỉ đọc). Cấu hình: ~/.config/ojs/.env
# Dùng: vjst-ojs reviews|articles|editors [--years 2025,2026|--all]|overdue|workload [2025,2026]
set -e
SKILL="${0:A:h}"
S="$SKILL/scripts"
PY="$HOME/.local/share/uv/tools/ojs/bin/python"
run_py() { "$PY" -s -E "$S/$1" "${@:2}"; }

# chạy trong thư mục tạm không có .env riêng để ojs chỉ đọc ~/.config/ojs/.env
WORK=$(mktemp -d); trap 'rm -rf "$WORK"' EXIT; cd "$WORK"

case "$1" in
  reviews)  ojs reviews fetch ;;
  articles) run_py fetch_articles.py ;;
  editors)  run_py fetch_editors.py "${@:2}" ;;
  overdue)  ojs reviews fetch; run_py fetch_articles.py; run_py fetch_editors.py; run_py overdue_report.py ;;
  workload) Y="${2:-$(date +%Y)}"
            ojs reviews fetch; run_py fetch_articles.py; run_py fetch_editors.py --years "$Y"; run_py se_workload.py ;;
  report-overdue)  run_py overdue_report.py ;;
  report-workload) run_py se_workload.py ;;
  *) echo "Dùng: vjst-ojs reviews | articles | editors [--years Y1,Y2 | --all] | overdue | workload [Y1,Y2] | report-overdue | report-workload"; exit 1 ;;
esac
