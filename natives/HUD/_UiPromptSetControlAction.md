---
ns: HUD
confidence: verified-medium
---
## _UI_PROMPT_SET_CONTROL_ACTION

```c
// 0x6B5F7DA74ACAD48B
int _UI_PROMPT_SET_CONTROL_ACTION(Prompt prompt, Hash controlAction);
```

Binds an input control action hash to a UI prompt. The hash must be the **lowercase** JOAAT hash of the `INPUT_*` name (matching standard RAGE `joaat`), not an uppercase hash or enum integer value.

Tested in the game on build 1.0.2.1 from a script fiber:

| `controlAction` passed | Source | Return value | Result |
|---|---|---|---|
| `0xB73BCA77` | `joaat("input_context")` | `0` | Accepted |
| `0xE6360A8E` | `joaat("input_pickup")` | `0` | Accepted; prompt displayed and triggered `_UI_PROMPT_IS_JUST_PRESSED` |
| `0xCEFD9220` | `joaat("input_enter")` | `0` | Accepted |
| `0xA9E6B03F` | Case-sensitive uppercase `"INPUT_CONTEXT"` | `4` | Rejected |
| `0x00000065` (`101`) | Raw enum index | `4` | Rejected |

## Parameters
* **prompt**: Prompt handle returned by `_UI_PROMPT_REGISTER_BEGIN`.
* **controlAction**: Lowercase JOAAT hash of an `INPUT_*` control action (for example `0xE6360A8E` for `"input_pickup"` or `0xB73BCA77` for `"input_context"`).

## Return value
`0` when the control action hash is recognized and bound; `4` when the hash is unrecognized.

## Examples
Bind `INPUT_PICKUP` to a prompt and check for acceptance

```cpp
int rc = HUD::_UI_PROMPT_SET_CONTROL_ACTION(prompt, 0xE6360A8Eu); // 0 = OK
```

## Research
```json
{
 "rva": "0x0450B7C0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1
}
```
