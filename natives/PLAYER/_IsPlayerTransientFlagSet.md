---
ns: PLAYER
confidence: verified-medium
---
## _IS_PLAYER_TRANSIENT_FLAG_SET

```c
// 0x61A08CBC8E835091
BOOL _IS_PLAYER_TRANSIENT_FLAG_SET(int player, int flag);
```

Checks if a zone rule is active for the player. Zone rules limit what the player can do inside an area, such as jumping, climbing or drawing a weapon.

The result covers all areas the player is in. It does not say which area set the rule. Scripts can also block an action without a zone rule, for example with [_DISABLE_WEAPON_SELECTION_FOR_PED](../WEAPON/_DisableWeaponSelectionForPed.md).

### Zone rules

There are 87 rules, with IDs 0 to 86. They are the values of enum `0xD4B5CA29` in [enums/b930.json](../../enums/b930.json).

**Name**: equals the name hash with case-sensitive joaat. A name marked (weak) has no other support and may be wrong, so use the ID. Unresolved means that the name is not known.

**Checked** says how the effect is known:

- **Tested**: confirmed in the game.
- **Code**: read from the game code, not confirmed in the game.
- **No**: taken from the name, not confirmed. Test it before you depend on it.
- **-**: the effect is not known.

| ID | Name | Name hash | Effect | Checked |
|---:|---|---|---|---|
| 0 | `DisableAggressiveGreets` | `0x315ADE73` | Blocks aggressive greetings. | No |
| 1 | `DisableNegativePromptEscalations` (weak) | `0x5FF8D4A4` | Stops negative interaction prompts from escalating. | No |
| 2 | `DisableDamage` | `0x04956470` | Disables damage. | No |
| 3 | `DisableDisturbances` | `0x0094AFE8` | Suppresses disturbances. | No |
| 4 | `DisableDoorBarging` | `0xE91A51D9` | Blocks barging through doors. | No |
| 5 | `DisableFiringInto` | `0x07DFEB9F` | Restricts firing into the area. | No |
| 6 | `DisableLoiterEscalations` | `0x03E4DB68` | Stops loitering from escalating. | No |
| 7 | `DisableLoiterReactions` | `0xFB54B277` | Suppresses reactions to loitering. | No |
| 8 | `DisableMaskEquip` | `0xAD064DCB` | Blocks putting on a mask. | No |
| 9 | `DisableMelee` | `0xB75CA25D` | Restricts melee. Some fights are still allowed. See 58. | Code |
| 10 | `DisablePlayerPedImpactEscalations` | `0x4A59B780` | Stops bumps into pedestrians from escalating. It does not stop the pedestrian from falling. Use 11 for that. | No |
| 11 | `DisablePlayerPedImpacts` | `0x55FF55AD` | Pedestrians no longer fall when the player bumps into them. | Tested |
| 12 | `DisablePlayersAttackingOtherPlayers` | `0x88E7572A` | Blocks players from attacking each other. | No |
| 13 | `DisableRobberyLocations` | `0x7F07535E` | Disables robbery locations. | No |
| 14 | `DisableStareEscalations` | `0x7DE7E758` | Stops staring from escalating. | No |
| 15 | `DisableStareReactions` | `0xE5F86D1E` | Suppresses reactions to staring. | No |
| 16 | `DisableTrespassing` | `0x5329D980` | Disables trespassing checks. | No |
| 17 | `DisableTrunkBreakIns` | `0x7E0B79D2` | Blocks breaking into vehicle trunks. | No |
| 18 | `DisableVehicleTheft` | `0x1BB3AC51` | Blocks vehicle theft. | Code |
| 19 | Unresolved | `0x6C436811` | Counts in the same vehicle ownership check as 18. How it differs from 18 is unknown. | Code |
| 20 | `DisableEnteringUnownedVehicles` (weak) | `0x2753C7D8` | Blocks entry into unowned vehicles. | No |
| 21 | `DisableFlaggedVehicleEntry` (weak) | `0xD5F4F97D` | Blocks entry into flagged vehicles. | No |
| 22 | `DisableWeaponEquipment` | `0xF42AE90E` | Blocks drawing a weapon. A weapon already in hand stays there. Some weapons can be exempt. | Tested |
| 23 | `DisableWeaponPickup` | `0x639331CE` | Restricts weapon pickup. | No |
| 24 | `DropCarriablesOnEnter` | `0x67137CC3` | Drops carried items on entry and restricts picking them up. | Code |
| 25 | Unresolved | `0x134725C3` | Blocks an interaction with some world pickups. Some items are exempt. | Code |
| 26 | Unresolved | `0x6D510003` | Unknown. Usually set together with 25. | - |
| 27 | `HideHolsteredWeapons` | `0x3B71707F` | Hides holstered weapons. | No |
| 28 | `HolsterWeaponOnEnter` | `0xB72646A8` | Puts the weapon away on entry when 22 is also set. Has no effect on a held weapon on its own. | Tested |
| 29 | `ForceHolsterWeaponOnEnter` | `0x9A36D21C` | Same result as 28 in every test. How it differs from 28 is unknown. | Tested |
| 30 | Unresolved | `0x668FB7B3` | Unknown. | - |
| 31 | `PreventWanted` | `0x1E618D4E` | Prevents a wanted level. | No |
| 32 | `RemoveMaskOnEnter` | `0xA076BB08` | Removes the player's mask on entry. | No |
| 33 | `RestrictTraversal` | `0xC284498B` | Blocks jumping and crouching. | Tested |
| 34 | `DisablePlayerJumping` | `0x7528CDB1` | Blocks standing and running jumps. | Tested |
| 35 | `DisablePlayerJumpingExceptWaterDive` | `0xBE9C6429` | Blocks standing and running jumps on land. The name says that diving into water still works, but that was not tested. | Tested |
| 36 | `DisableAutoJumping` | `0xF20C55B9` | Blocks automatic jumps. Manual jumps still work. | No |
| 37 | `DisableAutoStepUps` | `0xFB4BAA4B` | Blocks automatic steps up onto obstacles. | No |
| 38 | `DisablePlayerClimbing` | `0x24384321` | Blocks climbing. Jumping still works. | Code |
| 39 | `DisableLedgeGrab` | `0xC3410584` | Blocks grabbing a ledge. | No |
| 40 | `DisablePlayerCrouching` | `0xAD0B7BF7` | Blocks crouching. Jumping still works. | Tested |
| 41 | `DisablePlayerProne` | `0xBF3522FC` | Blocks the crouch button. Going prone was not tested. | Tested |
| 42 | `ReduceClimbHeight` | `0xE9738DD7` | Lowers the maximum climb height. | No |
| 43 | `ClimbWithHighDropsOnly` | `0x2DDA31CB` | Limits climbing to high drops. The height is unknown. | Code |
| 44 | `ClimbOverOnly` | `0x321BB6C9` | Allows only climbing over an obstacle. | Code |
| 45 | `DisablePlayerCover` | `0xD43A79D8` | Blocks taking cover. | No |
| 46 | Unresolved | `0x2D7E7766` | Cancels 44 while climbing is restricted, for example by 33 or 38. | Code |
| 47 | `DisablePlayerAimAndFire` (weak) | `0x70A8169D` | Blocks aiming and firing. | No |
| 48 | `DisableStepups` | `0x43C9A3D3` | Blocks stepping up onto obstacles. | Code |
| 49 | `DisableNegativePrompts` | `0x225DA666` | Hides negative interaction prompts. | No |
| 50 | `DisableMiddleFinger` | `0x0D3C1D77` | Disables the middle-finger gesture. | No |
| 51 | Unresolved | `0xC2C2D1B0` | Unknown. | - |
| 52 | `ForceOnlyMeleeEscalation` | `0xD4BD1E09` | Lets a conflict escalate to melee only. Works like ped config flag 776. | Code |
| 53 | `ClimbUpOnly` | `0x701D48C7` | Allows only climbing up. | Code |
| 54 | Unresolved | `0x497BBDCA` | Can stop an object from becoming an interaction target. Some collectibles and clothing are exempt. | Code |
| 55 | `DisableFriendlyAiming` | `0x5ED5508A` | Restricts aiming at friendlies. | No |
| 56 | `DisableNegativeEscalations` | `0x159C59ED` | Suppresses negative escalations. | No |
| 57 | `DisableAmbientRob` | `0x8A2C30D0` | Blocks ambient robbery interactions. | No |
| 58 | Unresolved | `0x96460B28` | Removes one of the exceptions that still allow melee when 9 is set. | Code |
| 59 | `ConcealWeapons` | `0xB3323A08` | Leaves the player unarmed on entry and blocks drawing a weapon. | Tested |
| 60 | `DestroyWeaponProjectiles` (weak) | `0x703F1DF4` | Destroys weapon projectiles. | No |
| 61 | `DisableGreetEscalations` | `0xE619983C` | Prevents greetings from escalating. | No |
| 62 | `DropCarriablePedsOnEnter` | `0xA23B6BD7` | Drops carried peds on entry and restricts picking them up. | Code |
| 63 | `DisablePlayerAimingAtPeds` | `0x0DE50AC8` | Blocks aiming at peds. | No |
| 64 | `DisablePlayerAimingAtHumanPeds` | `0x440187B3` | Blocks aiming at human peds. | No |
| 65 | `DisablePlayerAimingAtAnimalPeds` | `0x5DD337F1` | Blocks aiming at animal peds. | No |
| 66 | Unresolved | `0x210325EE` | Can block a negative prompt when either participant has the rule. An earlier interaction, such as a conversation or a dispute, can bypass it. | Code |
| 67 | Unresolved | `0x6314DFB6` | Makes [`_GET_IS_PED_ELIGIBLE_FOR_TRACKED_TYPE`](../PED/_GetIsPedEligibleForTrackedType.md) reject a ped when the criteria include bit 21 and the player has the rule. | Code |
| 68 | Unresolved | `0xE6EED361` | Changes how scenarios in the area are set up. The visible effect is unknown. | Code |
| 69 | `LimitPedEventReactions` (weak) | `0x607EE3E0` | Limits how peds react to events. | No |
| 70 | `DisablePlayerPushing` | `0x08D70E7B` | Blocks player pushing. | No |
| 71 | `ForceStopLandings` (weak) | `0xAC2F8340` | Forces a stop on landing. | No |
| 72 | Unresolved | `0x04360BC4` | Unknown. | - |
| 73 | `DisableSportsWeaponPickup` | `0x9EBA2FED` | Restricts pickup of sports equipment. | No |
| 74 | `DisableSportsWeaponUsage` | `0x80C4D85F` | Restricts using sports equipment as weapons. | No |
| 75 | `DisablePlayerWalkOver` (weak) | `0x65F48FA6` | Restricts walking over objects. | No |
| 76 | `DisableTokenMemories` (weak) | `0xE13EEE94` | Disables token memories. | No |
| 77 | `DisableTrackingDevices` (weak) | `0xF00796B1` | Disables tracking devices. | No |
| 78 | Unresolved | `0xA64D118F` | Unknown. | - |
| 79 | Unresolved | `0x936579E1` | Changes how the player opens doors. The exact effect is unknown. 79 wins if 80 is also set. | Code |
| 80 | Unresolved | `0xE7325659` | Changes how the player opens doors, in a different way than 79. The exact effect is unknown. | Code |
| 81 | Unresolved | `0x5A6CF9FF` | Can make [`_CAN_PED_DROP_WEAPON_GUID`](../WEAPON/_CanPedDropWeaponGuid.md) allow a drop that is otherwise restricted. 22 still blocks it. | Code |
| 82 | Unresolved | `0xD6F9AF6F` | Turns off an automatic climb-over-only mode. 44 still works. | Code |
| 83 | `DisableJackingVehicles` | `0x96CD0833` | Blocks carjacking. | No |
| 84 | Unresolved | `0xEEA99AD7` | Unknown. | - |
| 85 | `ClimbUpInPoolOnly` | `0xD1FF7164` | Allows only climbing up while in a pool. | Code |
| 86 | Unresolved | `0x8FB4CC86` | Unknown. | - |

### Use a rule in your own area

Create an area with [_CREATE_SCRIPT_AREA](../MISC/_CreateScriptArea.md) and give it a stock preset with [_APPLY_PRESET_TO_SCRIPT_AREA](../MISC/_ApplyPresetToScriptArea.md). The rules are active while the player is inside the area. They stop when you remove the area.

These presets contain only zone rules. The active rules were read in the game with the player inside the area and no wanted level.

| Preset | Active rules |
|---|---|
| `0x9E44810E` | 5 |
| `0xAFD5A2EB` | 10 |
| `0x2490B424` | 13 |
| `0xAB4A87C2` | 16 |
| `0xF6191EBA` | 60 |
| `0x349D4D61` | 62 |
| `0x1D95C873` | 70 |
| `0x31E7EC5F` | 6, 15 |
| `0xDEB49674` | 22, 59 |
| `0xACF778D2` | 34, 36, 38, 82 |
| `0x201B9186` | 2, 5, 17, 18, 22, 28 |
| `0x1EA3F558` | 0, 5, 8, 9, 11, 12, 17, 18, 24, 32, 56 |

A new preset replaces the rules from the previous one. It does not add to them.

### Rules in map data

Map areas store their rules in component `0xA9A4A9EF` of [structs/b930.json](../../structs/b930.json). `Rules` is at offset `0x0C` and `WantedRules` at `0x18`. Both use the rule IDs above. Each field is three 32-bit words. Rule `id` is bit `id % 32` of word `id / 32`.

## Parameters
* **player**: Player index from `GET_PLAYER_INDEX()`.
* **flag**: Zone rule ID, 0 to 86. The native does not check the range.

## Return value
`true` if the rule is active for the player. `false` if it is not, or if the player has no ped.

## Examples
Check if a zone stops the player from drawing a weapon

```cpp
constexpr int kDisableWeaponEquipment = 22;
constexpr int kConcealWeapons = 59;

int player = PLAYER::GET_PLAYER_INDEX();
bool weaponsBlocked = PLAYER::_IS_PLAYER_TRANSIENT_FLAG_SET(player, kDisableWeaponEquipment) ||
                      PLAYER::_IS_PLAYER_TRANSIENT_FLAG_SET(player, kConcealWeapons);
```

List all zone rules that are active for the player

```cpp
constexpr int kZoneRuleCount = 87;

int player = PLAYER::GET_PLAYER_INDEX();
std::vector<int> activeRules;
for (int rule = 0; rule < kZoneRuleCount; ++rule) {
    if (PLAYER::_IS_PLAYER_TRANSIENT_FLAG_SET(player, rule)) {
        activeRules.push_back(rule);
    }
}
```

Block weapons in an area that you created with `_CREATE_SCRIPT_AREA`

```cpp
// stock preset with rules 22 and 59
constexpr Hash kNoWeaponsPreset = 0xDEB49674u;

MISC::_APPLY_PRESET_TO_SCRIPT_AREA(area, kNoWeaponsPreset);
```

## Research
```json
{
 "rva": "0x04503500",
 "calls": 33,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "player ped -> player-info component (FUN_144da6540) +0x1080 bitset at +0x18, returns bit (flag & 31) of word flag>>5; scripts query flags 8, 9, 22, 59 with GET_PLAYER_INDEX"
}
```
