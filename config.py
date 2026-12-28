"""地域ごとに変わる設定。ほかの地域で使うときは、このファイルを書き換える。

GitHub のトークンと保存先のリポジトリは、環境変数(.env)で指定する。
"""

# イベントを取得する API。末尾に / を付けない
API_ORIGIN = "https://api.event.yamanashi.dev"

# カレンダーアプリに出る名前と説明
CALENDAR_NAME = "IT勉強会 - 山梨県"
CALENDAR_DESCRIPTION = "山梨県で開催されるIT勉強会イベントカレンダー"

# カレンダーを作ったプログラムを表す識別子(PRODID)
CALENDAR_PRODID = "-//yuukis//yamanashi-icalendar-updater//JP"

# 保存先のリポジトリにコミットするときの名前とメールアドレス
COMMITTER_NAME = "yamanashi-icalendar-updater"
COMMITTER_EMAIL = "yamanashi-icalendar-updater@yuukis.github.io"
