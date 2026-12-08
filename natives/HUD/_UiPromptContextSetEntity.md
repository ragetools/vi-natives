---
ns: HUD
aliases: ["_UI_PROMPT_CONTEXT_SET_VOLUME"]
confidence: verified-medium
---
## _UI_PROMPT_CONTEXT_SET_ENTITY

```c
// 0x998BDC41B2EF8BF9
void _UI_PROMPT_CONTEXT_SET_ENTITY(Prompt prompt, Entity entity);
```

Attaches a UI prompt's proximity context to a world entity (such as an NPC ped), typically paired with `_UI_PROMPT_CONTEXT_SET_RADIUS`.

Tested in the game on build 1.0.2.1 from a script fiber: attaching a standard prompt (`0xE6360A8E` `input_pickup`, label `0xAD12E456`, radius `5.0f`) to a street NPC obtained from `GET_PLAYER_INTERACTION_TARGET_ENTITY` completed without faulting (`handle = 127243`) and triggered `_UI_PROMPT_IS_JUST_PRESSED(prompt) == true` when pressing the bound button near the NPC.

## Parameters
* **prompt**: Prompt handle returned by `_UI_PROMPT_REGISTER_BEGIN`.
* **entity**: Entity to anchor the prompt context to.

## Examples
Attach an interact prompt to an NPC within 5 meters

```cpp
HUD::_UI_PROMPT_CONTEXT_SET_ENTITY(prompt, npcPed);
HUD::_UI_PROMPT_CONTEXT_SET_RADIUS(prompt, 5.0f);
```

## Research
```json
{
 "rva": "0x0450AD20",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "Resolves an entity ref and stores it with a zero offset in the prompt context (+0x50 block, same writer as CONTEXT_SET_POINT); it sits first in the region, so ..._SET_VOLUME would break the order before SET_POINT. [RDR2 same native: _UI_PROMPT_CONTEXT_SET_VOLUME] [RDR2 same native: _UI_PROMPT_CONTEXT_SET_VOLUME] [RDR2 "
}
```
