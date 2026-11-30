---
ns: ENTITY
confidence: rage.tools exe-ghidra-medium
---
## _SET_SIGN_TEXT_DIGITS

```c
// 0xE6A2A7B65BB06E72
void _SET_SIGN_TEXT_DIGITS(Entity p0, int slot, BOOL spaced, int digit0, int digit1, int digit2, int digit3, int digit4, int digit5, int digit6, int digit7);
```

## Parameters
* **p0**:
* **slot**:
* **spaced**:
* **digit0**:
* **digit1**:
* **digit2**:
* **digit3**:
* **digit4**:
* **digit5**:
* **digit6**:
* **digit7**:

## Research
```json
{
 "rva": "0x03C16220",
 "calls": 5,
 "arg_cells": 12,
 "return_cells": 0,
 "evidence": "entity text component slot gets a string built from the 8 ints with %d, space separator when BOOL, -2 -> '-', -1 skipped; twin of 0xF109 (text label)",
 "estimate": "ENTITY::_SET_SIGN_TEXT_DIGITS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, slot, BOOL spaced, 8 ints) -> 143c237d0: entity text component (144e8f430 with DAT_1492d7a14) slot gets a string of the ints (\"%d\", separator space when BOOL, -2 -> \"-\", -1 skipped) via 141f657f0 (64-byte slots, dirty bit +0x3d); scripts drive it from a keypad (keys 0-8 digit, 9 back, 10 zero, 11 clear) and clear it with all -1; the noun SIGN is a guess; sorts before twin "
}
```
