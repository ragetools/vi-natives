---
ns: HUD
confidence: verified-medium
---
## _UI_PROMPT_REGISTER_BEGIN

```c
// 0xA5AE6BE6FB06821B
Prompt _UI_PROMPT_REGISTER_BEGIN();
```

Allocates a new UI prompt and returns its handle. Configure the prompt (control action, text label, mode, optional entity/radius context), then finalize it with `_UI_PROMPT_END_REGISTRATION` and enable/show it with `_UI_PROMPT_SET_ENABLED` and `_UI_PROMPT_SET_VISIBLE`.

Tested in the game on build 1.0.2.1 from a script fiber:
- Returns a non-zero `Prompt` handle (e.g. `75530`, `194836`, `127243`).
- `_UI_PROMPT_IS_VALID(prompt)` returns `true` immediately after `_UI_PROMPT_REGISTER_BEGIN`, remains `true` after `_UI_PROMPT_END_REGISTRATION`, and drops to `false` after `_UI_PROMPT_DELETE(prompt)`.

## Return value
A non-zero `Prompt` handle on success, or `0` on failure.

## Examples
Register a bottom-right standard interact prompt

```cpp
int prompt = HUD::_UI_PROMPT_REGISTER_BEGIN();
if (prompt != 0) {
    HUD::_UI_PROMPT_SET_CONTROL_ACTION(prompt, 0xE6360A8Eu); // joaat("input_pickup")
    HUD::UI_PROMPT_SET_TEXT(prompt, 0xAD12E456);             // label hash
    HUD::_UI_PROMPT_SET_STANDARD_MODE(prompt, 0);
    HUD::_UI_PROMPT_SET_PRIORITY(prompt, 3000);              // PP_MissionCritical
    HUD::_UI_PROMPT_SET_TRANSPORT_MODE(prompt, 0);           // TransportDisplay_Any
    HUD::_UI_PROMPT_SET_TYPE(prompt, 9);                     // kPromptTypePlayerAction
    HUD::_UI_PROMPT_END_REGISTRATION(prompt);
    HUD::_UI_PROMPT_SET_ENABLED(prompt, TRUE);
    HUD::_UI_PROMPT_SET_VISIBLE(prompt, TRUE);
}
```

## Research
```json
{
 "rva": "0x044FBAD0",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 1
}
```
