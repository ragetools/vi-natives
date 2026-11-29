---
ns: AUDIO
confidence: rage.tools estimate low
---
## _NOTIFY_LAW_REPORTS_PLAYER_ARRESTED

```c
// 0x37C2A57BF1776B43
void _NOTIFY_LAW_REPORTS_PLAYER_ARRESTED();
```

## Research
```json
{
 "rva": "0x04BF6E10",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "AUDIO::_NOTIFY_LAW_REPORTS_PLAYER_ARRESTED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 0 args -> 14243cb90: if report-system state DAT_14a9fbdcc == 3 or enable flag DAT_14a9fbdd1 is off -> 142437860(1,0,-1) clears queued reports (lock DAT_14a9fbde8, 15000 ms default), else builds a report about the local player (14243cc00, DAT_14ab56e38) and posts it (140365c60); one call in the busted/wasted flow (f_228 == 0x2935D83F); 'arrested' is a guess"
}
```
