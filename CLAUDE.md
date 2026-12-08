# Medical Hunger and Thirst Penalties by Expand

The FOMOD installs exactly one DLTX patch. All presets use the same destination
file and change only negative eat_satiety and positive eat_thirstiness values
for the same 27 medicine and drug sections. The LTX numbers are fixed.
The percentages are reductions, so the retained fractions are 0.75, 0.50 and 0.25.

Baselines are Anomaly item files plus GAMMA Medications Balance and Actor
Damage Balancer. Checked against base GAMMA, dev2, and v34 - fatal error mod
setup with its drinks and radiation rebalancing add-on. The items reassigned to
the medical inventory tab from the drink file are outside the patch scope.
Verify effective values if another addon changes the same keys, because DLTX
sets literals. The legacy MCM source is preserved outside the package.

The workspace-only src/gamedata junction points at the 50% option for the existing
MO2 live link. Package builds use the numbered option folders.

Expand confirmed in-game testing of 0.2.0 before the 1.0.0 release.

## In-game checks

- Install each preset via MO2 and check that exactly one patch exists under
  gamedata/configs. Check the engine log for DLTX errors after loading a save.
- From the same save at moderate hunger and thirst, use an Akvatab at each
  preset. Its baseline values are -0.125 satiety and +0.2 thirstiness.
  Expect -0.09375 and +0.15, -0.0625 and +0.1, or -0.03125 and +0.05.
- Repeat with the radiation protector, a medicine without a hunger penalty,
  and an ordinary drink. Verify the effective config and compare actual changes
  with expected values after allowing for natural hunger and thirst.
  Record when another source obscures an observed meter change.
