.PHONY: run setup config list-calendars

run:
	uv run python src/main.py

list-calendars:
	uv run python src/main.py --list-calendars

setup:
	uv sync

config:
	@if [ ! -f config.env ]; then \
		cp config.env.example config.env; \
		echo "config.env を作成しました。内容を編集してから make run を実行してください。"; \
	else \
		echo "config.env は既に存在します。"; \
	fi
