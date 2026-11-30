---
ns: AUDIO
aliases: ["_TUNE_PLAYER_RADIO"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _TURN_PLAYER_RADIO_OFF

```c
// 0xCCF4C8D984F88D22
void _TURN_PLAYER_RADIO_OFF(BOOL toggle);
```

## Parameters
* **toggle**:

## Research
```json
{
 "rva": "0x04BFA680",
 "calls": 4,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "(bool): station from 140643db0(radio manager, 1) (override, else the player's vehicle radio +0xf90), then the category-8 SharedBy10 message; vehicleracing calls it (0) when the chosen station is \"off\", else 5F75 | third blind reading agrees: _TURN_PLAYER_VEHICLE_RADIO_OFF"
}
```
