---
ns: ENTITY
confidence: rage.tools estimate low
---
## _SET_SIGN_TEXT_DIGITS

```c
// 0xE6A2A7B65BB06E72
void _SET_SIGN_TEXT_DIGITS(Entity p0, int p1, BOOL p2, int p3, int p4, int p5, int p6, int p7, int p8, int p9, int p10);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:
* **p6**:
* **p7**:
* **p8**:
* **p9**:
* **p10**:

## Research
```json
{
 "rva": "0x03C16220",
 "calls": 5,
 "arg_cells": 12,
 "return_cells": 0,
 "estimate": "ENTITY::_SET_SIGN_TEXT_DIGITS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, slot, BOOL spaced, 8 ints) -> 143c237d0: entity text component (144e8f430 with DAT_1492d7a14) slot gets a string of the ints (\"%d\", separator space when BOOL, -2 -> \"-\", -1 skipped) via 141f657f0 (64-byte slots, dirty bit +0x3d); scripts drive it from a keypad (keys 0-8 digit, 9 back, 10 zero, 11 clear) and clear it with all -1; the noun SIGN is a guess; sorts before twin "
}
```
