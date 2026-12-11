# 대기열

`cardealor_cop` 은 2026-12-11 등록했지만 **게시 정지 상태**다(`../account.json` 의 `status: paused`).
사용자가 재개를 말할 때까지 이 폴더에 대기열을 만들지 않는다.

재개하면 다른 계정과 같은 모양으로 넣는다:

    queue/<YYYY-MM-DD>/a/  01.jpg … caption.txt  meta.json  sources.txt
    queue/<YYYY-MM-DD>/b/  reel.mp4  caption.txt  meta.json  sources.txt

`meta.json` = `{"ep": N, "title": "...", "format": "carousel" | "reel", "posted": false, "media_id": null}`
7일 지난 날짜 폴더는 `git rm` 으로 정리한다.
