# Medical Hunger Penalty by Expand

Adjust the hunger cost of using medical items with one MCM slider. The player keeps
the specified percentage of the item's current LTX penalty. Default is 50%.
100% passes through GAMMA's behavior. 0% cancels the penalty.

The public item-use callback offsets the queued negative satiety change before the
engine clamps it. The fixed filter is `kind = i_medical` and `eat_satiety < 0`.
Skip custom timed engine medicine influences (`apply_time_sec >= 0`). Do not use
the satiety property to read or restore hunger. Inventory previews use raw config values.

## In-game verification plan

- In profiles `G.A.M.M.A` and `v34 - fatal error mod setup`, use an Akvatab with
  room on the hunger bar for the full penalty. Compare the next condition update
  at 100%, 50% and 0%. With configured satiety -0.125, expect losses of 0.125,
  0.0625 and 0 respectively, plus normal elapsed-time hunger. If another setting
  or mod changes the item's value, calculate expected results from the effective LTX.
- Repeat near empty satiety, after a save reload, and with food and a medical
  item whose satiety is zero or positive. This should show correct clamping,
  one correction per dose, and passthrough for items outside the filter.
- Check Apply, Reset, Default, and Discard and reopen MCM in English and Russian.
  With MCM absent or no saved value, expect 50% still. Compare thirst from the
  same item at both slider endpoints. Record a case as unverified if the dose
  was canceled or an unrelated hunger change obscured the result.
