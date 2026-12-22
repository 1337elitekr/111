---
name: live-check
description: 조식 시간 중 지금 추가 조리가 필요한지 확인한다. 예 /live-check 07:50
argument-hint: "[HH:MM]"
---

# 조식 중 확인

`floor-manager`에게 시각 $ARGUMENTS 기준 현황을 맡긴다. 시각이 비어 있으면 사용자에게 묻는다.
답은 "지금 조리할 메뉴"부터 다섯 줄 이내로 전한다.
