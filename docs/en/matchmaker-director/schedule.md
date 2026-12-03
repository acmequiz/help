# Schedule

Schedule shows every match of the event: which teams meet, in which room, in which round. Here you make the matches of a stage, look at them three ways, move a team or a match by hand, record a forfeit, and re-plan what has not been played when something changes. Every change to the plan makes a new revision, so you always know which plan the rooms are working from.

## What you can do here {#what}

- Make the matches of a stage, or look at a blank schedule before anyone is known.
- See the matches by room, by team or by round.
- Move a team to another seat, or swap two matches, and check the change before you keep it.
- Change the start time of a round or a break.
- Record a forfeit, or clear one.
- Re-plan the matches that have not started.
- Print and export the schedule, and announce room changes on Kiosk.

## The toolbar {#toolbar}

The bar across the top has three view buttons, **By room**, **By team** and **By round**, and two filters: **Division**, to show one division or all, and **Room group**, to show one group of rooms or all. The filter for room groups shows only when the event has room groups. The bar says which revision of the plan you are looking at, such as “Revision 3”. On its right are four buttons: **Re-plan**, **Blank schedule**, **Print and export** and **Generate**.

!!! screenshot "director-schedule-toolbar"
    The Schedule toolbar: the three views, the two filters, the revision, and the four buttons.

With no matches yet, the screen says so, and points to Generate on a stage, or Blank schedule.

## Generate the matches {#generate}

Press **Generate**. The window **Generate matches** makes the matches of one stage and places them in its rooms and the event's rounds. Pick the **Stage**. Under **What Generate makes**, Director says how many matches and teams it makes, and which rounds they use. If the day does not have room, **Fixes for the day** lists what would make it fit. When the stage already has matches, the window says what it replaces and how many of them were edited by hand. A line lists any teams that meet again, and **Matches for each team** says how many matches each team plays, how many seats it has, and whom it meets.

Press **Make the matches** to make them, or **Cancel** to change nothing. Match numbers start again after the event's last number. If the stage's teams are not all known yet, Generate waits; the stage says why on [Stages](stages.md).

!!! screenshot "director-schedule-generate"
    The Generate matches window with a stage picked and the counts of what it makes.

## Blank schedule {#blank}

Press **Blank schedule** to see the whole schedule before anyone is known: the rooms and the times, with a place held for each team. Nothing is saved. Press **Close** when you are done.

!!! screenshot "director-schedule-blank"
    The Blank schedule window with rooms and times and places held for teams.

## The three views {#views}

**By room** has a column for each room, with the quizmaster's name and how many teams it seats, and a row for each round. **By team** has a row for each team, with its matches in order and where it plays. **By round** lists each round with its matches. Each match is a card with its number, its stage and round, its status and the teams in their seats. A card for a free place says “Free”.

!!! screenshot "director-schedule-views"
    The Schedule in the By room view, with cards for matches and free places.

A match opens its record when you press its number. The status words come from the model, and a card marked “Edited by hand” says a person moved something in it. A match that has started cannot be moved.

### Change a time {#time}

Press **Change time** beside a round or a break to change when it starts and how long it is. Pick when it starts and its **Length** in minutes, and press **Save time**. Later rounds follow.

## Move a team or a match {#move}

Pick up a match, or a team, and put it down in another place: press the card to pick it up, then press another match to swap with it or a free place to move it to. ++esc++ puts it down. A team in the **Teams** list on the side is placed the same way: drag it onto a seat, or press it and then a seat. Drag a placed team back to the list to clear its seat. Each seat has a button to take the team out.

Nothing is kept at once. Director shows the change as **Proposed** on the cards, and the box **Check this change** says what Keeping it makes: “Proposed:” and a summary, and “Keeping it makes revision” and a number. **Why it cannot be kept** lists clashes, such as a team in two rooms at once. **Warnings** lists things to look at that do not stop you. Press **Keep** to keep the change, or **Discard** to drop it.

!!! screenshot "director-schedule-check"
    The box Check this change, with a proposed move, a warning and the Keep and Discard buttons.

When you place several teams, the box **Check these placements** lists them under **Placements**. Press **Keep this change** (or “Keep these” and a number of changes), or **Cancel**. A match with an empty seat plays with one team fewer.

## Forfeits {#forfeit}

Press **Forfeit…** on a match to record that a team did not play. The window asks **Which team forfeits?** and **Why (required)**: say why in a note. For a match of two teams, the other team takes first place, for its wins and places only, and the match counts as played. In a match of three or four teams, the team takes last place with 0 points, and the other teams still play. Press **Record the forfeit**, or **Cancel**.

To undo it, press **Clear the forfeit** on the match. The window asks why (optional) and the match is back as not played.

!!! screenshot "director-schedule-forfeit"
    The Forfeit window with two teams to pick from and the note box.

## Re-plan {#replan}

Press **Re-plan** when something changes after matches were made: a room is lost, a team withdraws, a round moves. The window **Re-plan** shows the plans Director can offer, and only matches that have not started change. Nothing changes until you apply one.

- **Fresh** makes the unplayed matches again from the stages.
- **Patch** keeps what you placed and moves only what no longer fits.

Each plan has counts of **Matches**, **Rooms** and **Rounds** it changes. Under **Why** is the reason for the plan. **Matches that change** lists them, **Teams affected** the teams, and **Rooms to tell** the rooms that need to be told. **Question sets** says whether any team gets a set it has already played. **Later stages** lists the lines of later stages the plan would make out of date; none stops you from applying it. Press the plan's apply button to apply it, or **Keep the schedule as it is** to change nothing. The plan becomes a new revision.

!!! screenshot "director-schedule-replan"
    The Re-plan window with the Fresh and Patch plans side by side and the matches that change.

After a re-plan, the band **Waiting for a re-plan** says what is left to do: some matches may have no place yet. **Preview the re-plan** opens the window again, and **Print the changed sheets** prints the room and team sheets that changed. The tile **Needs you** lists the later stages that still need a fix, and says whether it stops the morning.

## Print and export, and Kiosk {#print}

**Print and export** opens the print window for the schedule, starting with the room sheets.

When a re-plan moves a match to another room, **Announce the room changes on Kiosk** puts the changes on the Kiosk screens. The band says until when it is offered. Once it is on, the band says since when, and **Take it off Kiosk** removes it. It also comes off by itself at the time the band shows.

## Keys {#keys}

- ++tab++ moves between the toolbar, the cards and the buttons, and ++enter++ picks a card up or puts it down.
- ++arrow-up++, ++arrow-down++, ++arrow-left++ and ++arrow-right++ move between seats when you place a team.
- ++delete++ clears a seat.
- ++esc++ puts a card down or closes a window and changes nothing.
- ++ctrl+k++ finds any command by name.

## See also {#see-also}

- [Stages](stages.md)
- [Event setup](setup.md)
- [Teams and quizzers](teams.md)
- [Check-in](checkin.md)
