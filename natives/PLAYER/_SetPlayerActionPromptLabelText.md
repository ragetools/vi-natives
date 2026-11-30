---
ns: PLAYER
aliases: ["_SET_INTERACTION_LABEL"]
confidence: rage.tools exe-ghidra-medium
---
## _SET_PLAYER_ACTION_PROMPT_LABEL_TEXT

```c
// 0xDA932CAEE92F54FB
void _SET_PLAYER_ACTION_PROMPT_LABEL_TEXT(int action, Any text);
```

## Parameters
* **action**:
* **text**:

## Research
```json
{
 "rva": "0x045077B0",
 "calls": 209,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "copies a localized text (string helper of _BLIP_SET_TEXT) into command 0x146625a50 queued on the class-0xD5CBB7E8 action; scripts pass CREATE_LOCALIZED_TEXT(\"open_door\"), price strings: the prompt's text",
 "estimate": "PLAYER::_SET_INTERACTION_LABEL",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low,order: (interaction, string) queues command vtable 0x146625A50 with the copied text on the class-0xD5CBB7E8 object; renamed from ACTION_PROMPT to the shipped noun (_REGISTER_STANDALONE_INTERACTION and _REGISTER_INTERACTION_ON_TRIGGERED act on this class); field meaning still a guess, and SET_INTERACTION_* sorts before the listing-guess lower neighbour _SET_PED_SHOULD_IGNORE_AVOIDANC"
}
```
