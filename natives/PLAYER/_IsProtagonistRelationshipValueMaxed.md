---
ns: PLAYER
aliases: ["IS_SLEEP_IN_PROGRESS"]
confidence: rage.tools exe-ghidra-consensus
---
## _IS_PROTAGONIST_RELATIONSHIP_VALUE_MAXED

```c
// 0x66290311F0CBB909
BOOL _IS_PROTAGONIST_RELATIONSHIP_VALUE_MAXED();
```

## Return value

## Research
```json
{
 "rva": "0x04503890",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 1,
 "evidence": "manager DAT_14a94b7a8 int +0x17c > 99, on the same manager as the +0x194 relationship level; one condition class returns it; that +0x17c is the relationship value is a guess | blind second reading: _IS_PROTAGONIST_RELATIONSHIP_STAT_MAXED"
}
```
