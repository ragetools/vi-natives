---
ns: DATABINDING
aliases: ["_DATABINDING_REMOVE_DATA_ENTRY"]
confidence: rage.tools estimate medium
---
## DATABINDING_REMOVE_DATA_ENTRY

```c
// 0xFABE0D25F5166C72
void DATABINDING_REMOVE_DATA_ENTRY(unsigned int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044CD300",
 "calls": 4,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "DATABINDING::DATABINDING_REMOVE_DATA_ENTRY",
 "estimate_confidence": "medium",
 "estimate_evidence": "order-audit: local: odd one out among DATABINDING_READ_INT < DATABINDING_REGISTER_OBJECT < SET_UIAPP_EVENT_HANDLER < UI_CREDITS_RELEASE < DATABINDING_REMOVE_DATA_ENTRY < UI_CREDITS_START < UIAPP_GET_HANDLE_BY_HASH < UILOG_SET_CACHED_OBJECTIVE_STEP_COUNT < UILOG_SET_CACHED_OBJECTIVE_STEP_STATE; RDR2 name; (entryId) -> 14238f690 removes the id from data manager DAT_149e24970 (14230d1f0); scripts cal"
}
```
