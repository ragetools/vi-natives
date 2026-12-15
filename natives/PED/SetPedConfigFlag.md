---
ns: PED
confidence: verified-medium
---
## SET_PED_CONFIG_FLAG

```c
// 0x40BE3B9CE6EC01B3
void SET_PED_CONFIG_FLAG(Ped ped, int flagId, BOOL value);
```

Turns one config flag of a ped on or off. Each flag changes one thing about how the ped behaves, such as whether it can jump, talk or flee. It works on one ped, not on all peds.

A flag stays set until it is cleared, so there is no need to set it every frame. Read it with [GET_PED_CONFIG_FLAG](GetPedConfigFlag.md). Some flags are already on by default, so save the old value before a temporary change and restore it after.

### Config flags

There are 1116 flags, with IDs 0 to 1115. They are the values of enum `ePedScriptConfigFlags` (`0x8FBDF0C8`) in [enums/b930.json](../../enums/b930.json). Do not use `ePedConfigFlags`. It is a different list with different IDs.

The tables show a selection. The enum has more names. Many flags have no known name.

**Tested in the game**

Tested on the player.

| ID | Name | Effect |
|---:|---|---|
| 25 | `PCF_DisableMelee` | Blocks punches. |
| 197 | `PCF_BlockWeaponSwitching` | Blocks drawing a weapon. Switching between weapons was not tested. |
| 519 | `PCF_DisableCrouching` | Blocks crouching. |
| 527 | `PCF_DisableJumping` | Blocks jumping. Climbing still works. |
| 528 | `PCF_DisableClimbing` | Blocks climbing. Jumping still works. |
| 540 | Unresolved | Sprinting does not drain stamina. |

**Not tested**

These effects are taken from the names. Test a flag before you depend on it.

#### Movement

| ID | Name | Effect |
|---:|---|---|
| 36 | `PCF_DisableLadderClimbing` | Blocks climbing ladders. |
| 529 | `PCF_DisableAutoJumping` | Blocks automatic jumps. |
| 532 | `PCF_ClimbOverOnly` | Allows only climbing over an obstacle. |
| 271 | `PCF_ForceInjuredMovement` | Forces the injured walk. |
| 476 | `PCF_DisableInjuredMovement` | Blocks the injured walk. |
| 368 | `PCF_DisableDoorBarge` | Blocks barging through doors. |
| 369 | `PCF_DisableDoorInteractionTask` | Blocks the door interaction. |

#### Weapons and melee

| ID | Name | Effect |
|---:|---|---|
| 12 | `PCF_ForcedAim` | Keeps the ped aiming. |
| 169 | `PCF_DisablePickups` | Blocks pickups. |
| 737 | `PCF_BlockWeaponFire` | Blocks firing. |
| 242 | `PCF_DisableMeleeKnockout` | Blocks melee knockouts. |
| 273 | `PCF_DisableAllMeleeTakedowns` | Blocks melee takedowns. |
| 131 | `PCF_DisableGrappleByPlayer` | Stops the player from grappling this ped. |
| 776 | `PCF_ForceOnlyMeleeEscalation` | Lets a conflict escalate to melee only. |
| 827 | `PCF_DisablePushing` | Blocks pushing. |

#### Damage

| ID | Name | Effect |
|---:|---|---|
| 106 | `PCF_OneShotWillKillPed` | One shot kills the ped. |
| 209 | `PCF_NoCriticalHits` | Turns off critical hits on the ped. |
| 211 | `PCF_DrownsInWater` | The ped can drown. |
| 245 | `PCF_DisableHeadGore` | Turns off head gore. |
| 264 | `PCF_AllowMissionPedKnockOut` | A mission ped can be knocked out. |
| 463 | `PCF_NeverKillWhenTrapped` | A trapped ped is not killed. |

#### Reactions

| ID | Name | Effect |
|---:|---|---|
| 7 | `PCF_DontInfluenceWantedLevel` | Crimes against the ped do not affect the wanted level. |
| 23 | `PCF_RunFromFiresAndExplosions` | The ped runs from fire and explosions. |
| 59 | `PCF_DisableExplosionReactions` | The ped does not react to explosions. |
| 69 | `PCF_DisablePanicInVehicle` | The ped does not panic in a vehicle. |
| 113 | `PCF_CantWitnessCrimes` | The ped does not witness crimes. |
| 135 | `PCF_DisableEvasiveStep` | The ped does not step out of the way. |
| 229 | `PCF_DisableEvasiveDives` | The ped does not dive out of the way. |
| 375 | `PCF_AllowMissionPedToFlee` | A mission ped can flee. |
| 983 | `PCF_CannotSee` | The ped cannot see. |

#### Interaction

| ID | Name | Effect |
|---:|---|---|
| 98 | `PCF_DisableTalkTo` | The player cannot talk to the ped. |
| 634 | `PCF_DisableTalk` | The ped does not talk. |
| 221 | `PCF_DisableAimLockOntoThisPed` | Blocks aim lock-on to the ped. |
| 237 | `PCF_ForceInteractionLockonOnTargetPed` | Forces the interaction lock-on to the ped. |
| 241 | `PCF_DisableInteractionLockonOnTargetPed` | Blocks the interaction lock-on to the ped. |

#### Vehicles and groups

| ID | Name | Effect |
|---:|---|---|
| 3 | `PCF_DontAllowToBeDraggedOutOfVehicle` | The ped cannot be dragged out of a vehicle. |
| 21 | `PCF_FallsOutOfVehicleWhenKilled` | The ped falls out of the vehicle when killed. |
| 51 | `PCF_PreventAutoShuffleToDriversSeat` | The ped does not move over to the driver's seat. |
| 72 | `PCF_LeaveEngineOnWhenExitingVehicles` | The engine stays on when the ped gets out. |
| 103 | `PCF_NotAllowedToJackAnyPlayers` | The ped cannot jack a player's vehicle. |
| 222 | `PCF_NeverLeavesGroup` | The ped stays in its group. |

## Parameters
* **ped**: The ped to change. The call does nothing if the entity is not a ped.
* **flagId**: Config flag ID, 0 to 1115. Higher values are ignored.
* **value**: `true` turns the flag on, `false` turns it off.

## Examples
Stop stamina drain for the player

```cpp
constexpr int kNoStaminaDrain = 540;

PED::SET_PED_CONFIG_FLAG(PLAYER::PLAYER_PED_ID(), kNoStaminaDrain, true);
```

Change a flag for a while, then restore the old value

```cpp
constexpr int PCF_DisableJumping = 527;

Ped ped = PLAYER::PLAYER_PED_ID();
BOOL before = PED::GET_PED_CONFIG_FLAG(ped, PCF_DisableJumping);
PED::SET_PED_CONFIG_FLAG(ped, PCF_DisableJumping, true);

// later
PED::SET_PED_CONFIG_FLAG(ped, PCF_DisableJumping, before);
```

Set several flags on another ped

```cpp
constexpr int PCF_DisableTalkTo = 98;
constexpr int PCF_CantWitnessCrimes = 113;
constexpr int PCF_DisableEvasiveStep = 135;

for (int flag : {PCF_DisableTalkTo, PCF_CantWitnessCrimes, PCF_DisableEvasiveStep}) {
    PED::SET_PED_CONFIG_FLAG(ped, flag, true);
}
```

## Research
```json
{
 "rva": "0x04BD8670",
 "calls": 22824,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "hash identity: GTA VI hash = swapped+inverted gta5 hash 0x1913FE4CBF41C463 (SET_PED_CONFIG_FLAG)"
}
```
