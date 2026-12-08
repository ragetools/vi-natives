---
ns: HUD
confidence: verified-medium
---
## _UI_PROMPT_CONTEXT_SET_RADIUS

```c
// 0x48835B97F38E7FFE
void _UI_PROMPT_CONTEXT_SET_RADIUS(Prompt prompt, float radius);
```

Sets the activation radius (in meters) for a UI prompt anchored to an entity or world point.

Tested in the game on build 1.0.2.1 from a script fiber alongside `_UI_PROMPT_CONTEXT_SET_ENTITY(prompt, npc)` with `radius = 5.0f`: completed without faulting and allowed triggering `_UI_PROMPT_IS_JUST_PRESSED(prompt)` when near the NPC.

## Parameters
* **prompt**: Prompt handle returned by `_UI_PROMPT_REGISTER_BEGIN`.
* **radius**: Activation radius in meters.

## Examples
Set a 5-meter interaction radius on an entity prompt

```cpp
HUD::_UI_PROMPT_CONTEXT_SET_ENTITY(prompt, npcPed);
HUD::_UI_PROMPT_CONTEXT_SET_RADIUS(prompt, 5.0f);
```

## Research
```json
{
 "rva": "0x0450ADE0",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 0
}
```
