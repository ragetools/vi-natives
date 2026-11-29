---
ns: MISC
confidence: rage.tools estimate low
---
## TELEMETRY_SHOP_SELL

```c
// 0x807374B2B1D90EDE
void TELEMETRY_SHOP_SELL(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044CB1E0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MISC::TELEMETRY_SHOP_SELL",
 "estimate_confidence": "low",
 "estimate_evidence": "list-signature,confidence:low: RDR2 name; (Guid) -> 141d67620: if the Guid is the current shop item (145ea6690) clears it (145ac0360/145b52a10 with 0) then 1458c5a10; one call before the script's own item removal; only list name that sorts in TELEMETRY_SHOP_PURCHASE..0x9904"
}
```
