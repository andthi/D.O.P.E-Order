# D.O.P.E — User manual

D.O.P.E is a stand-alone ballistic calculator on an e-paper screen: come-up card, wind call, NRL Hunter and PRS stages, mountain hunting. It works without a phone, without a network and without a connected rangefinder. The radio stays off, except during an update.

> ⚠️ D.O.P.E is a shooting aid. Always confirm your come-ups on paper, at known distances.

---

## 1. Getting started

### Switching on and off

The **POWER button** is on the top edge of the device, on the left.

- **Switch on**: hold the button for about 1 second. A short press does not wake the device, so it does not switch on by accident in a bag.
- **Switch off**: hold the button for 1 second, from any screen. Everything is saved. The "SWITCHED OFF" screen stays on, with a mark that shows where the button is.

| Splash screen | Switched off |
|---|---|
| ![Splash screen](manuel/01_demarrage.png) | ![Switched off](manuel/41_eteinte.png) |

The splash screen shows the version, the screen and the active profile while loading. It closes by itself after 2.5 s, or as soon as you touch the screen.

### First start

1. **Language**: choose **ENGLISH**, **FRANÇAIS** or **ITALIANO**. You can change it later in SETUP → SYSTEM.
2. **Touch calibration**: touch the centre of each of the 9 crosses with your fingertip (see [§ 12](#calibration-and-touch-test)). If a tap lands too far from its cross, the device asks you to do it again.
3. Then check your **units** and your **gun profile** ([§ 3](#3-preparing-your-rifle)).

![Language choice](manuel/02_langue.png)

---

## 2. The screen and the buttons

### The tabs

The bottom bar opens the four tabs:

| Tab | Content |
|---|---|
| **DOPE** | The full come-up card, like a printed card |
| **STAGE** | The targets of the current stage (NRL Hunter or PRS, depending on the discipline). Not shown in the STAND discipline. |
| **WIND** | The wind call (direction, speed) and the air temperature |
| **SETUP** | Units, gun, stage, display, system |

### The title bar

The black bar at the top shows:

- the screen **title**, on the left;
- the screen **buttons** (CARD | TABLE, CLEAR, BACK…);
- **EFF**, the effective wind: the crosswind part of the wind call, with its side. `EFF 10.4R` means 10.4 mph from the right;
- the **units** and the **battery**, on the right (`YD MIL 87%` = ranges in yards, corrections in milliradians, battery at 87%).

### The physical buttons

| Button | Action |
|---|---|
| **Side buttons** | Wind speed: left = −1 step, right = +1 step, on every screen. After a missed shot, one press recomputes every target. |
| **Home** | Back, or close a window |
| **POWER** (hold 1 s) | Switch on / off |

### Conventions

- **R** / **L**: correction to the right / to the left. `R 0.8` = hold or dial 0.8 right. The letter is shown at 0 too.
- The **wind** is always given by the direction it **comes from**, target in front of you (12 o'clock = headwind).
- Corrections are rounded to the unit's step: 0.1 MRAD or 0.25 MOA.
- Anything that erases something asks for a **NO / YES** confirmation.

![Confirmation](manuel/22_confirmation.png)

---

## 3. Preparing your rifle

### Units

**SETUP → UNITS**:

- range: yards or meters;
- angle: MOA or MRAD;
- correction unit: clicks or the angle unit (click value in SETUP → GUN);
- wind speed: mph, ft/s, km/h or m/s;
- bullet velocity: fps or m/s;
- sight height, temperature, pressure: in / °F / inHg or cm / °C / hPa;
- spin drift included: on or off.

![Setup, units](manuel/12_reglages_unites.png)

### Gun profiles

**SETUP → GUN** lists your profiles (up to 8). The ▶ triangle marks the **active** profile, the one every card uses. On the right, a summary of the selected profile, with its gyroscopic stability (SG).

| Button | Action |
|---|---|
| **NEW PROFILE** | Creates a profile: a copy of the selected profile, or one of the 8 factory loads (see below) |
| **EDIT** | Opens the profile editor |
| **ACTIVE** | Makes this profile active |
| **CURVE** | Shows the trajectory |
| **REMOVE** | Deletes the profile (with confirmation) |

![Setup, gun](manuel/13_reglages_arme.png)

#### Factory loads

**NEW PROFILE** opens a window: **COPY** (in black) duplicates the selected profile; the 8 other boxes create a profile filled in from the manufacturer's published data. The cross closes without creating anything.

| Profile | Load | BC | MV | Twist | Zero |
|---|---|---|---|---|---|
| 6.5 CM 140 ELD-M | Hornady Match | G7 0.315 | 2710 fps | 1:8 | 100 yd |
| .308 175 SMK | Federal Gold Medal | G1 0.505 | 2600 fps | 1:10 | 100 yd |
| .300 WM 195 ELD-M | Hornady Match | G7 0.294 | 2930 fps | 1:10 | 100 yd |
| 7MM-08 150 ELD-X | Hornady Precision Hunter | G7 0.289 | 2770 fps | 1:9.5 | 100 yd |
| .223 73 ELD-M | Hornady Match | G7 0.200 | 2790 fps | 1:8 | 100 yd |
| .300 BLK 110 V-MAX | Hornady BLACK | G1 0.290 | 2375 fps | 1:8 | 100 yd |
| .22 LR 40 CENTER-X | Lapua Center-X | G1 0.172 | 1073 fps | 1:16 | 50 m |
| .243 90 ELD-X | Hornady Precision Hunter | G1 0.409 | 3150 fps | 1:10 | 100 yd |

These are catalogue values: **measure your muzzle velocity with a chronograph** and correct the twist rate, sight height and zero range for your rifle. When the manufacturer does not publish the bullet length, the field shows "to measure": spin drift and stability stay at zero until it is entered.

![Factory loads](manuel/46_profils_usine.png)

### Editing a profile

Touch a field to enter it. Everything is saved automatically; **DONE** closes the editor.

| Field | What to enter |
|---|---|
| Name | The profile name |
| Drag model, ballistic coef. | G1 or G7, and the BC published by the manufacturer |
| Muzzle velocity | Measured with a chronograph if possible. Entering a new velocity clears the trued velocity. |
| Trued velocity | The one found by truing (see [§ 6](#6-truing-the-come-ups)), used instead of the muzzle velocity. Touch to clear it and go back to the muzzle velocity. "none" if the profile is not trued. |
| Bullet weight, diameter, bullet length, twist | For spin drift and stability (RH = right-hand twist, LH = left-hand). For a left-hand twist, type the rate with a "-" in front: the keypad shows RH or LH depending on what is typed. |
| Sight height, zero range, zero offset | Your zero setting |
| Zero temp, station pressure, humidity | The conditions on the day of the zero |
| Powder sens. | Velocity change with temperature (fps/°F or m/s/°C), if you know it |
| Click value | Your turret's click (touch to change) |
| Trued come-ups | Range-by-range truing from earlier versions: still applied. Touch to clear them. |

![Profile editor](manuel/16_profil.png)

**BC bands**: some manufacturers publish several BCs by velocity. Touch **BALLISTIC COEF.**: the **BC BANDS** window takes up to 5 BCs, each with its velocity threshold. The solver switches BC as the bullet slows down. **ADD BAND** adds a BC, **DELETE LAST** removes the last one.

![BC bands](manuel/19_bandes_bc.png)

### Trajectory curve

**CURVE** (in GUN or in the editor) draws the drop (solid line) and the drift (dotted line) of the profile, with the line of sight, the zero and your targets. Touch the curve or use ◄ ► to move the cursor. At the top, the readout gives the range, drop, come-up and velocity. Handy to check a profile right after entering it.

![Trajectory curve](manuel/14_courbe.png)

### Stage

**SETUP → DISCIPLINE**: the discipline, then the settings of its stages.

| Setting | Effect |
|---|---|
| **Discipline** | **NRL HUNTER** (targets A to D), **PRS** (stages of up to 10 targets), **STAND** (practice session at the range) or **HUNT** (mountain hunting: **SHOT** tab, see [§ 10](#10-mountain-hunting-shot-tab)). It changes the content of the STAGE tab and what a tap on the DOPE card does. In **STAND**: no STAGE tab (DOPE · WIND · SETUP), no timer, and touching a line of the DOPE card always opens truing (the header shows TAP: TRUEING, without CLEAR). In **HUNT**, as in STAND: no timer, and touching a line of the DOPE card opens truing. NRL and PRS stages stay saved. |
| **Stage timer** | Depending on the discipline: in **NRL HUNTER**, **OFF**, **4:00** or **6:00**; in **PRS**, **OFF** or **2:00**; in **STAND**, no timer. The tab only shows the settings of the chosen discipline: in **PRS**, the timer alone; in **STAND**, no setting. Each discipline keeps its own setting. A countdown in the STAGE and DOPE tabs (see *Stage timer*) |
| **Engagement rules** | NRL HUNTER only. **ON** (default): the stage format and the order of fire are picked before the stage, on the timer or NEW STAGE window, and the banner recalls them ([§ 7](#stage-format)). **OFF**: no format and no order, no NEW STAGE window and no banner; the 4 slots A to D are filled as you like, without sorting, and the timer window shows the time only. |
| **Range entry** | NRL HUNTER only. **ASSISTED** (default): the keypad opens by itself and chains when the slot does not matter (NEAR / FAR order, or 1 target). **MANUAL**: it never opens by itself, touch the slot to fill; NEAR / FAR sorting stays on. Greyed out with ENGAGEMENT RULES: OFF, since without an order the keypad does not chain. |

![Stage settings](manuel/20b_reglages_stage.png)

### Display

**SETUP → DISPLAY**:

| Setting | Effect |
|---|---|
| **Front light warm · cold** | The two front-light colours on one line, from 0 to 100% in steps of 10% |
| **DOPE range** | First and last range of the card. The start goes from **50** to 100, 200, 300… The card shows as many lines per column as the screen can hold legibly: 22, or 19 when the timer banner is shown, keeping the WIND CALL corner free under the last column, up to 2500. Beyond the load's maximum reach (a slow load, a .22 LR for example), lines show "--". If the chosen range does not fit at the current step, **the step moves by itself to the next one that fits** (10 → 20 → 25 → 50 → 100): for example, at a step of 10, 300 to 600 fits; moving the end to 700 selects the step of 20. Turning the timer on can also move to the next step, because its banner takes room. Making the range smaller again does not go back to the finer step: touch it if you want it. |
| **DOPE step** | Gap between two lines: 10, 20, 25, 50 or 100. Changing the step shortens the end if the card can no longer show it all. Under the buttons, the current maximum end is shown. Examples starting from 50, without timer: step 10 → 300, step 20 or 25 → 1100, step 50 → 2300, step 100 → 2500. The text under the buttons reminds you that the step widens by itself when the range needs it. |
| **Table VEL/TOF cols** | Adds the velocity (T = transonic) and the time of flight to the TABLE view |

![Display](manuel/20_reglages_mode.png)

---

## 4. Wind and temperature

**WIND tab**.

- **Direction**: hold the device facing the target (12 o'clock = **TARGET**) and touch the dial where the wind **comes from**. The direction snaps in 15° steps (half an hour). Fine-tune with ◄ ►, or touch the value to type the clock (4.5 = 4:30).
- **Speed**: − and +, or touch the value to type it. The side buttons change it too, from any screen.
- The centre of the dial shows the **crosswind share** (87% = almost full value; "FULL VALUE" at 3 or 9 o'clock).
- **Air temperature**: touch it and type the day's temperature. Warmer air is less dense, so the bullet drops less. If the profile has a powder sensitivity, the muzzle velocity follows the temperature too. Until a temperature is entered, the solver uses the zero temperature.

| WIND tab | Entering the temperature |
|---|---|
| ![Wind](manuel/11_vent.png) | ![Temperature](manuel/39_temperature.png) |

Every card is recomputed at once, and **EFF** follows in each title bar.

### Wind bracket MIN / MAX (NRL HUNTER)

In NRL HUNTER, the **SINGLE | MIN / MAX** switch, right of SPEED, lets you enter the wind as a bracket, for example 8 to 12 mph, when it varies during the stage.

- **MIN** and **MAX** are each set with − +, or by touching the value to type it. MIN cannot go above MAX: raising MIN above MAX raises MAX with it, and the other way round.
- The bracket starts from the current speed when you turn it on.
- **The hold is the middle of the bracket.** Since drift is proportional to wind speed, this is exactly halfway between the drift at MIN and the drift at MAX. Every card (DOPE, NRL) uses this middle.
- The **NRL cards** show both drifts, at the MIN wind and at the MAX wind, with MIN and MAX above each value (for example R0.5 and R0.9). The **NRL table** does the same: range and come-up keep their size, the two drifts are aligned on the same line.
- The title bar shows the bracket ("8-12 mph"). The WIND CALL corner of the DOPE card shows it as "8 - 12", with MIN and MAX under each value; its size adapts to fit in the corner.
- The side buttons shift MIN and MAX together.
- **SAVE STAGE** keeps the bracket with the stage.
- **SINGLE** goes back to a single speed: the middle of the bracket. In PRS and STAND, the wind stays a single speed.

| Bracket in the WIND tab | NRL cards: drift at MIN and MAX |
|---|---|
| ![Wind MIN / MAX](manuel/52_vent_min_max.png) | ![NRL MIN / MAX](manuel/53_nrl_vent_min_max.png) |

---

## 5. The DOPE card

**DOPE tab**. The whole range fits on one screen, like a printed card. Each line gives:

- the **range**;
- the **come-up**;
- the wind **drift**, with its side (R/L).

Hundreds are separated by a solid line. The bottom-right corner always shows the **wind call**; touch it to open the WIND tab. The DOPE range is limited so that this corner always has room under the last column.

![DOPE card](manuel/03_dope_carte.png)

### Picking targets with a tap

With **TAP: NRL** (or **TAP: STAGE** in PRS), touch a line to make it the **next target**, in order:

- **NRL Hunter**: A, then B, C, D. A 5th target is refused with a message.
- **PRS**: targets 1 to 10 of the active stage.

Touch a line again to remove it. **CLEAR** empties every target. Picked lines are shown in black, with their letter.

| DOPE card in PRS | "4 targets max" message |
|---|---|
| ![DOPE card in PRS](manuel/27_dope_carte_prs.png) | ![Message](manuel/05_message_4_cibles.png) |

### TABLE view

The **CARD | TABLE** button switches to a table in bigger characters. At a step of 10, a bar at the bottom jumps straight to a hundred (300, 400, 500…); at other steps, **< PREV** and **NEXT >** turn the pages. The step is set in SETUP → DISPLAY. The velocity and time-of-flight columns are optional. When the timer is on, its banner is shown above the table.

![TABLE view](manuel/23_dope_tableau.png)

---

## 6. Truing the come-ups

When the shot does not hit where the solver says, tell the device where it hit: this is **truing**. It adjusts the profile's **velocity** so that the solver lands on your impact, and **every range follows**.

1. On the DOPE card, **long press** (0.7 s) the line of the range you shot. A plain tap also works in **TAP: TRUEING** and in STAND.
2. Say where the impact was from the point of aim: **LOW 1.0**, **LOW 0.1**, **HIGH 0.1**, **HIGH 1.0** (in MIL or MOA). The come-up that would have hit is shown below, the original solution at the top right.
3. **SAVE**. A message gives the new velocity, for instance "Velocity trued: 2710 -> 2649 fps".

![Truing](manuel/04_calage.png)

- **One far shot is enough**, ideally where the bullet has already slowed down a lot (600 m and beyond). At short range the velocity changes the come-up too little: the device asks you to true farther.
- **True again whenever you like**: a new truing starts from the trued velocity.
- The trued velocity shows in the profile (**TRUED VEL.**). Touch it to go back to the measured velocity. A new velocity typed from the chronograph or the load test also clears the trued velocity.
- Set the chronograph velocity, sight height and zero first: truing corrects what is left.

---

## 7. NRL Hunter stage

**NRL HUNTER** discipline, **STAGE tab**: the targets A to D fill the screen (4, 2 or 1 depending on the stage format, below).

- Touch a target to **type the exact range** read on the rangefinder. **CLR** then **CONFIRM** empties the target.
- With the **NEAR → FAR** or **FAR → NEAR** order, or in the **1 TARGET** format, the keypad opens by itself (**ASSISTED** entry, the default in SETUP → DISCIPLINE): when the **STAGE** tab opens, or after **START** on the timer or NEW STAGE window. After each **CONFIRM**, it opens again for the next range (the name of the next target, TARGET B for instance, turns white on black for one second to mark the change of target): type the ranges one after the other, in any order. **CANCEL** stops. Nothing opens when every target of the format is set. With LEFT / RIGHT or no order, touch the slot to fill.
- **CARD | TABLE** chooses between big cards and a range · come-up · drift table.
- **CLEAR** (at the top) empties the targets for the next stage. Without the timer, it also opens the **NEW STAGE** window (format and engagement order, below).
- **STAGES LIST** opens your saved stages; **SAVE STAGE** saves this one ([§ 9](#9-managing-stages)).

| Cards | Table |
|---|---|
| ![NRL, cards](manuel/06_nrl_cartes.png) | ![NRL, table](manuel/07_nrl_tableau.png) |

![Entering a range](manuel/08_nrl_saisie_distance.png)

Targets are kept when the device is switched off.

### Stage format

An NRL Hunter stage is shot as **1 TARGET · 4 POSITIONS**, **2 TARGETS · 2 POSITIONS** or **4 TARGETS · 1 POSITION** (default). The format is picked where the engagement order is (below), before the stage, and kept with it. Format and order need **ENGAGEMENT RULES: ON** (SETUP → DISCIPLINE, the default).

- **The number of targets** sets the number of slots: A to D, A and B, or A alone. The 4 slots stay in place, from the top; those outside the format (B to D, or C and D) are greyed out and do not respond, in the card and the table view.
- **In 1 TARGET · 4 POSITIONS**, the range only changes by a few metres from one position to the next: one slot is enough. There is no order to pick (the order buttons are greyed out), and the keypad opens by itself.
- **A stage can have fewer targets than its format**: 0, 1 or 2 in 2 TARGETS, 0 to 4 in 4 TARGETS. Empty slots are filled later, on the STAGE tab or in the builder.
- **Moving to a smaller format** keeps the first targets (A, then B) and clears the others.
- On the DOPE card, you cannot pick more targets than the format holds.

| No timer: NEW STAGE | Timer window |
|---|---|
| ![Format on the NEW STAGE window](manuel/58_format_nouveau_stage.png) | ![Format on the timer window](manuel/59_format_chrono.png) |

| 2 targets · 2 positions | 1 target · 4 positions |
|---|---|
| ![Two targets](manuel/60_format_2_cibles.png) | ![One target](manuel/61_format_1_cible.png) |

### Engagement order

In NRL Hunter, a stage often sets an order of fire: **LEFT → RIGHT**, **RIGHT → LEFT**, **NEAR → FAR** or **FAR → NEAR**. D.O.P.E keeps it with the stage, and **A is always the first target to shoot**.

- **Where to pick it:** on the **stage timer** window ([§ 9](#stage-timer)) or, when the timer is off, on the **NEW STAGE** window. That window opens on an empty stage, when the STAGE or DOPE tab opens, and after **CLEAR**. Touch an order to pick it, touch it again to remove it, then **START** (or the cross).
- **NEAR → FAR and FAR → NEAR:** the ranges sort themselves. Type them in any slot: A gets the nearest (or the farthest), B the next one, and so on. Changing the order sorts the targets already typed again. A named target keeps its name when it changes slot.
- **LEFT → RIGHT and RIGHT → LEFT:** D.O.P.E does not know where the targets are. Type the left (or right) target in A, and so on.
- **Reminder:** the format and the order are shown in a black banner above the targets ("2 TARGETS · 2 POS.  NEAR → FAR"). With the timer, they take the place of the word TIME, on the DOPE tab too. Without the timer, touching the banner reopens the window to change them; with no format or order picked, there is no banner.

| Timer window | No timer: NEW STAGE |
|---|---|
| ![Order on the timer window](manuel/54_chrono_ordre.png) | ![NEW STAGE window](manuel/55_nouveau_stage.png) |

| Banner, no timer | Banner, with the timer |
|---|---|
| ![Order banner](manuel/56_bandeau_ordre.png) | ![Order in the timer banner](manuel/57_bandeau_ordre_chrono.png) |

---

## 8. PRS stage

**PRS** discipline, **STAGE tab**: the targets of the active stage, up to 10.

- **CARD view** (default): two rows of cards. Beyond 6 targets, the cards get more compact.
- **TABLE view**: the screen turns to **portrait**, one line per target. Turn the device a quarter turn.
- ◄ ►: previous / next stage.
- Touching a card opens that target in the stage builder.
- **EDIT** opens the stage builder.

| 5 targets | 8 targets |
|---|---|
| ![PRS, 5 targets](manuel/28_prs_cartes.png) | ![PRS, 8 targets](manuel/33_prs_8_cibles.png) |

<img src="manuel/34_prs_tableau.png" alt="PRS, table view in portrait" width="300">

### The stage builder

On the left: the stage name (touch it to rename) and the list of targets. On the right, for the selected target:

- **LABEL**: the target's name ("Gong", "Barricade"…);
- the **range**: touch it to type it, or use −25, −5, +5, +25;
- **STAGE CALL / TARGET WIND**: the switch picks the target's wind. **STAGE CALL**: it takes the general call. **TARGET WIND**: it keeps its own wind (starting from the general call). Below, the **EFFECTIVE WIND** box shows the wind used, like the wind call of the DOPE tab: the speed in big with its unit, and the small clock. Touch it to open the target wind window, like the WIND tab: touch the clock at the hour the wind comes from (or ◄ ►), set the speed with − +, then **CONFIRM** (or the ✕ cross at the top right, or the Back button). A change in the window switches the target to TARGET WIND; the cards then show its wind;
- **ANGLE**: the shooting angle to the target, in degrees (−5, −1, +1, +5; positive uphill, negative downhill, up to ±45°). The range to enter is the rangefinder's, along the line of sight. The come-up is corrected; the angle is shown under ELEV on the cards. 0° = flat;
- **DELETE**, **▲ MOVE UP**, **▼ MOVE DOWN**: delete the target, move it up one place, move it down one place.

To add a target, touch **+ ADD TARGET**, the free line under the last target of the list.

At the bottom: **NEW STAGE**, **DELETE STAGE**, and **DONE** to go back.

![PRS stage builder](manuel/31_prs_editeur.png)

![Target wind entry](manuel/32_prs_vent_cible.png)

In NRL Hunter, the same builder handles the targets A to D (as per the format), without wind or angle per target (they all take the wind call, flat). The letter follows the target's position; **LABEL** adds your name to it ("GONG", up to 23 characters; a name that is too long is cut on screen, before the range): the NRL screen then shows "A · GONG" on the card, or the name under the letter in the table view. Instead of wind and angle:

- **ENGAGEMENT**: the stage format ([§ 7](#stage-format)), 4 TARGETS / 1 POSITION, 2 TARGETS / 2 POSITIONS or 1 TARGET / 4 POSITIONS. A format with fewer slots than the targets set is greyed out. It can be set on an empty stage too. It is kept with the stage, and shown in the stages list;
- **SAVED WIND**: the wind call (speed @ clock) at the moment of **SAVE STAGE** on the NRL screen. It is shown here and in the stages list; reopening the stage does not change the active wind.

![NRL stage editor](manuel/10_nrl_editeur.png)

---

## 9. Managing stages

Each discipline has its own stages: up to 6, of 4 targets in NRL Hunter and of 10 in PRS.

### Stage timer

Turn it on in **SETUP → DISCIPLINE → STAGE TIMER**: 4:00 or 6:00 in NRL Hunter, 2:00 in PRS (no timer in STAND).

- Each time the **STAGE** tab opens, a window shows the stage name, the time in big (MIN : SEC) and **▶ START**. The cross at the top right closes it without starting the timer. The duration is changed in the settings. If the stage still holds ranges, the window does not open: the banner shows **START** (clear the ranges or save the stage to get it back).
- Once started, the timer is shown in a banner **above the targets**, to the second. It keeps running if you change tab, and the window does not come back while it runs.
- The same banner is shown at the top of the **DOPE** screen (CARD and TABLE views): you keep the time in sight while reading the come-ups. The timer window also opens when the DOPE tab opens, as long as the timer is not running and the stage has no ranges.
- **RESET** puts it back to the chosen duration and reopens the window. After the window is closed, **START** in the banner reopens it too.
- The banner is black and shows **TIME** and the time left. In NRL Hunter, the format and the engagement order take the place of TIME. At **0:00**, it shows **TIME UP**.
- In NRL Hunter, the window also offers the **format** and the **engagement order** ([§ 7](#stage-format)).

![Timer window](manuel/44_chrono_fenetre.png)

![Timer above the targets](manuel/45_chrono.png)

### Saving a stage

**SAVE STAGE** (STAGE tab in NRL Hunter) saves the targets and the points as a **new stage**, then **clears the ranges**: the saved stage keeps its ranges, and the STAGE screen is emptied to type the next stage (from an unsaved working stage, a new empty stage is opened). The saved stage is found in **STAGES LIST**.

- The suggested name is the **next free one**: if "Stage 1" exists, the device suggests "Stage 2"; after "Stage 9", it suggests "Stage 10".
- An existing stage is **never overwritten**: if you type a name already in use, the new stage gets the next number ("Cliff" becomes "Cliff 2") and a message tells you so.
- **POINTS**: − and +, or touch the value to type it.
- **ENGAGEMENT**: the format picked before the stage is already selected. A format with fewer slots than the ranges set is greyed out.
- The **wind call** (speed @ clock) is kept with the stage.

![Saving a stage](manuel/38_enregistrer_stage.png)

After **SAVE**, the confirmation window recalls what was saved: name, points, engagement, wind and target ranges. **OK** closes it.

![Stage saved](manuel/39_stage_enregistre.png)

### The stages list

**STAGES LIST**: on the left, your stages (▶ = open stage), with their points and number of targets. On the right, the details of the selected stage.

| Button | Action |
|---|---|
| **OPEN** | Shows this stage in the STAGE tab (PRS) |
| **RENAME** | Changes its name (PRS) |
| **EDIT** | Opens the stage builder |
| **REMOVE** | Deletes the stage (with confirmation) |
| **POINTS** | Changes the stage's points |
| **NEW STAGE** | Creates an empty stage, numbered next |
| **CLEAR ALL** | Deletes every stage of the discipline (with confirmation) |

The list is **empty at first**, and empty again after **CLEAR ALL** or deleting the last stage: it shows an empty box with "No saved stage", then says below that you can add your stages from the STAGE tab or with the **NEW STAGE** button. The STAGE tab stays usable: the ranges you type go into an unsaved working stage, which **SAVE STAGE** adds to the list (a new empty stage is then opened for what comes next).

In NRL Hunter, there is no OPEN or RENAME: touch a stage to make it active (▶), then **BACK** shows it in the STAGE tab; the name is changed in the builder (**EDIT**).

| NRL Hunter stages | PRS stages |
|---|---|
| ![NRL stages](manuel/09_nrl_liste_stages.png) | ![PRS stages](manuel/30_prs_liste_stages.png) |

---

## 10. Mountain hunting (SHOT tab)

Pick **SETUP → DISCIPLINE → HUNT**. The STAGE tab becomes **SHOT**: the range read on the rangefinder gives the come-up and the drift at once, in big.

![SHOT tab](manuel/62_chasse_tir.png)

**The shot**
1. At the bottom of the screen, touch **ENTER RANGE** and type the rangefinder range. The button stays black and then shows "RANGE  420 m": touch it to correct.
2. Set the shot **ANGLE** (on the right, above TEMPERATURE · AIR and ALTITUDE) with **−** and **+**, one degree at a time, or touch the angle to type it (negative downhill). If the rangefinder shows an already compensated range, leave the angle at 0°: the slope would be counted twice. In the mountains the angle changes the come-up a lot: a 400 m shot at −25° needs clearly less come-up than on the flat.
3. Read the **COME-UP** and the **DRIFT**, with an arrow for the direction (▲ up, ◄ ► left, right). Under each value: its size at the shot range (cm, or inches in imperial units); in clicks mode, also the value in MIL or MOA. In the same card, under the line: the energy, the velocity and the time of flight at the game, and "TRANSONIC" if the bullet drops below the speed of sound.

**Landmarks** (right column): while waiting, range up to 4 landmarks in advance (a rock, a forest edge, a gully), each with its angle. Their come-up and drift are always shown. When the game shows up near a landmark, touch its line: it goes big. Touching the line already picked, or an empty line, opens the range keypad. **CLEAR** (title bar) empties the shot and the landmarks.

**Conditions**
- **TEMPERATURE · AIR**: the current temperature (the same as in the WIND tab).
- **ALTITUDE**: the altitude of the shot. The device derives the pressure from it (standard atmosphere): the thinner air at altitude reduces the come-up at long range. As long as no altitude is entered ("--"), the zero pressure (profile) is used. The altitude only applies in HUNT.
- The wind is set in the **WIND** tab, as in the other disciplines.

**Ethical range**: in **SETUP → DISCIPLINE**, pick the **MINIMUM ENERGY** you require on the game (in joules, or ft-lb with imperial units). The SHOT tab then shows, at the top, the **ETHICAL RANGE** of your load: the range where the energy drops below that threshold. A bar shows the shot range against that limit (◆ MAX), and a label says **ETHICAL SHOT**, or **TOO FAR** in black beyond. The right threshold depends on the game and the regulations: it is yours to set.

![Hunting settings](manuel/63_chasse_reglages.png)

The DOPE card stays available for the overview, and truing (§ 6) works as elsewhere.

---

## 11. Entering a value

### Keypad

The keypad fills the screen: digits on the left (laid out like a phone), actions in the right column with a big **CONFIRM** button at the bottom. The current value is **highlighted**:

- type a digit: it **replaces** the value;
- the backspace key (⌫) erases the last character and lets you correct the suggested value;
- **-** changes the sign;
- **CONFIRM** without typing anything keeps the value;
- **CLR** empties the field, **CANCEL** (right of the value) closes without changing anything.

You can type without waiting for the screen: keys pressed during a refresh are all taken into account, in order, and the screen updates in one go.

### Keyboard

Same idea for names: typing replaces the suggested name. Touch the text to place a **cursor** where you want: keys insert there, the backspace key (⌫) erases the character before the cursor. The keyboard is laid out like a phone's: QWERTY in English, AZERTY in French, digits on the first row. The **Shift** arrow (bottom left) switches between upper and lower case; the last row gives **CANCEL**, the dash, the slash, the space, the full stop and **CONFIRM**.

| Keypad | Keyboard |
|---|---|
| ![Keypad](manuel/17_pave_numerique.png) | ![Keyboard](manuel/18_clavier.png) |

---

## 12. System: language, screen, touch, update

**SETUP → SYSTEM**.

![Setup, system](manuel/21_reglages_systeme.png)

### Language

**ENGLISH**, **FRANÇAIS** or **ITALIANO**. The language is kept even after a factory reset.

### Cleaning the screen

E-paper can keep faint traces of previous screens (ghosting). The screen never flashes by itself during use. **CLEAN THE SCREEN** does a full refresh: the screen flashes black once, then the traces are gone.

### Calibration and touch test

**TOUCH → CALIBRATE** runs the 9-cross calibration again: touch the centre of each cross with your fingertip. **TEST** shows the 9 targets and marks where each tap is detected, with its offset from the nearest target. Calibrate again if taps land beside the buttons.

| Calibration | Test |
|---|---|
| ![Touch calibration](manuel/43_calibrage_tactile.png) | ![Touch test](manuel/42_test_tactile.png) |

### Firmware update

![System: update](manuel/51_systeme_maj.png)

**Check for an update** (the easiest, with Internet):

1. **SETUP → SYSTEM → CHECK FOR UPDATE**.
2. The first time, choose your Wi-Fi network (home router, or your phone's hotspot) and type its password. The **#+=** key of the keyboard gives the symbols. The device remembers this network: the next times, it connects to it directly.
3. The device checks whether a newer version exists. If so, it shows its number and what changes: **INSTALL**. If not: "D.O.P.E is up to date".
4. Download and installation run by themselves, then the device restarts. Keep it switched on until then. The battery must be at least 20%.

| Choosing the network | New version |
|---|---|
| ![Wi-Fi networks](manuel/47_maj_reseaux.png) | ![New version available](manuel/48_maj_disponible.png) |

| Installing | If it fails |
|---|---|
| ![Download](manuel/49_maj_telechargement.png) | ![Failure](manuel/50_maj_echec.png) |

If it fails (password, no Internet, download cut off), a message says why: **TRY AGAIN**, **OTHER NETWORK** or **CLOSE**. Nothing is installed until the received file is complete and checked. Profiles, stages and settings are kept.

**With a `firmware.bin` file**, without Internet:

**Over Wi-Fi** (**FROM A PHONE** button, no router or Internet needed):

1. **FROM A PHONE**. The device creates its own Wi-Fi network; its name (`DOPE-xxxx`) and password are shown.
2. Connect your phone or computer to this network.
3. Open `http://192.168.4.1` in the browser.
4. Choose the `firmware.bin` file, then **SEND**.
5. Progress is shown on both screens. Keep the device switched on until it restarts.

![Update over Wi-Fi](manuel/40_wifi.png)

**From the SD card**: copy `firmware.bin` to the root of the card, then **FROM THE SD CARD**.

In every case, the file is checked before installation. Only official D.O.P.E update files (encrypted) are accepted. An invalid file or an interrupted transfer leaves the installed version untouched. If the new version does not start, the device goes back to the previous one at the next restart.

### Factory reset

**FACTORY RESET** (top right) erases profiles and stages and restores the factory settings, after confirmation. The language is kept.

---

## 13. Files and backup

Everything is saved automatically on the SD card (or in the internal memory if there is no card), in the `BALLISTIC` folder:

| File | Content |
|---|---|
| `STATE.TXT` | Units, wind call, front light, active profile and stage, last screen, language |
| `PROFILES.TXT` | Up to 8 gun profiles, with their trued velocity |
| `STAGES.TXT` | The NRL Hunter and PRS stages |
| `COMEUPS.TXT` | A printable come-up card for the active profile and wind |

These are text files (`key=value`): you can prepare or back up your profiles on a computer.

---

## 14. How reliable is the solver

The D.O.P.E ballistic engine was developed for the device and runs on it directly. It relies on the reference methods of long-range shooting:

| Calculation | Method |
|---|---|
| Trajectory | Point-mass model, standard **G1** and **G7** drag tables, single BC or stepped by velocity |
| Integration | 4th-order Runge-Kutta, one step every 4 m |
| Air | Density from temperature, pressure and humidity |
| Wind drift | **Didion** method |
| Spin drift | **Litz** formula, stability after **Miller** |
| Angled shots (PRS) | Come-up corrected for the shooting angle |

**Verification.** Results were compared with **py-ballisticcalc**, an independent open-source ballistic calculator: 3 loads (6.5 Creedmoor 140 gr, .308 175 gr, 6 mm 108 gr), 3 air conditions (15 °C / 1013 hPa, 30 °C / 900 hPa, −5 °C / 1020 hPa / 80%), from 100 to 1000 m.

| Shot | Largest come-up gap | Largest drift gap |
|---|---|---|
| Flat | 0.01 mrad | 0.01 mrad |
| Slope up to ±30° | 0.10 mrad | 0.06 mrad |

Flat, the gap stays far below the 0.1 mrad shown; on a slope, it reaches this rounding at most. Beyond 1000 m, the solver is checked against an exact method up to 4000 m.

**What makes the accuracy in the field** is mostly your data: measure the muzzle velocity with a chronograph, check the sight height and the zero, then true the come-ups on your real impacts ([§ 6](#6-truing-the-come-ups)). Coriolis and aerodynamic jump are not computed: their effect stays small at NRL Hunter and PRS distances.
