# Schedule

Schedule shows every match of the event: which teams meet, in which room, in which round. Here you make the matches of a stage, look at them three ways, move a team or a match by hand, record a forfeit, re-plan what has not been played when something changes, and plan the rounds and breaks of each day. Every change to the plan makes a new revision, so you always know which plan the rooms are working from.

## What you can do here {#what}

- Make the matches of a stage, or look at a blank schedule before anyone is known.
- See the matches by room, by team or by round.
- Move a team to another seat, or swap two matches, and check the change before you keep it.
- Change the start time of a round or a break.
- Record a forfeit, or clear one.
- Re-plan the matches that have not started.
- Plan the days of the event: their rounds and breaks, by hand or by time.
- Announce room changes on Kiosk.

## The tabs and the toolbar {#toolbar}

The screen has five tabs: **By room**, **By team** and **By round** show the matches three ways, **Days and rounds** plans the days (see [Days and rounds](#days-rounds)), and **Officials & Helpers** puts officials in rooms (see [Officials and helpers](#officials)). Use ++left++ and ++right++ to move between them. A warning mark on **Days and rounds** says a round runs into the next one.

On the three tabs that show matches, a line at the top says when each day ends, with ▲ and the minutes over when a day runs past its finish-by time. Its button **Change day settings** opens Days and rounds. The bar under it has two filters: **Division**, to show one division or all, and **Room group**, to show one group of rooms or all. The filter for room groups shows only for an event that was set up with room groups. The bar says which revision of the plan you are looking at, such as “Revision 3”. On its right are three buttons: **Re-plan**, **Blank schedule** and **Generate**.

!!! screenshot "director-schedule-toolbar"
    The Schedule screen's five tabs and its toolbar: the two filters, the revision, and the three buttons.

With no matches yet, the screen says so, and points to Generate on a stage, or Blank schedule.

When a stage was changed after its matches were made, a notice “Changed after Generate” sits above the tabs. It says what changed in each stage, with a button “Re-plan” and the stage's name that opens [Re-plan](#replan) for that stage.

## Generate the matches {#generate}

Press **Generate**. The window **Generate matches** makes the matches of one stage and places them in its rooms and the event's rounds. Pick the **Stage**. Under **What Generate makes**, Director says how many matches and teams it makes, and which rounds they use. If the day does not have room, a list of fixes for the day says what would make it fit. When the stage already has matches, the window says what it replaces and how many of them were edited by hand. A line lists any teams that meet again, and **Matches for each team** says how many matches each team plays, how many seats it has, and whom it meets.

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

Press **Change time** beside a round or a break to change when it starts and how long it is. Pick when it starts and how long it is, in minutes, and press **Save time**. Later rounds follow.

## Move a team or a match {#move}

Pick up a match, or a team, and put it down in another place: press the card to pick it up, then press another match to swap with it or a free place to move it to. ++esc++ puts it down. A team in the list of teams on the side is placed the same way: drag it onto a seat, or press it and then a seat. Drag a placed team back to the list to clear its seat. Each seat has a button to take the team out.

Nothing is kept at once. Director shows the change as **Proposed** on the cards, and the box **Check this change** says what Keeping it makes: “Proposed:” and a summary, and “Keeping it makes revision” and a number. **Why it cannot be kept** lists clashes, such as a team in two rooms at once. A list called “Warnings” shows things to look at that do not stop you. Press **Keep** to keep the change, or **Discard** to drop it.

!!! screenshot "director-schedule-check"
    The box Check this change, with a proposed move, a warning and the Keep and Discard buttons.

When you place several teams, the box “Check these placements” lists them under “Placements”. Press “Keep this change” (or “Keep these” and a number of changes), or “Cancel”. A match with an empty seat plays with one team fewer.

## Forfeits {#forfeit}

Press **Forfeit…** on a match to record that a team did not play. The window asks **Which team forfeits?** and **Why (required)**: say why in a note. For a match of two teams, the other team takes first place, for its wins and places only, and the match counts as played. In a match of three or four teams, the team takes last place with 0 points, and the other teams still play. Press **Record the forfeit**, or **Cancel**.

To undo it, press **Clear the forfeit** on the match. The window asks why (optional) and the match is back as not played.

!!! screenshot "director-schedule-forfeit"
    The Forfeit window with two teams to pick from and the note box.

## Re-plan {#replan}

Press **Re-plan** when something changes after matches were made: a room is lost, a team withdraws, a round moves. The window **Re-plan** shows the plans Director can offer, and only matches that have not started change. Nothing changes until you apply one.

- **Fresh** makes the unplayed matches again from the stages.
- **Patch** keeps what you placed and moves only what no longer fits.

Each plan has counts of **Matches**, **Rooms** and **Rounds** it changes. Under “Why” is the reason for the plan. “Matches that change” lists them, “Teams affected” the teams, and “Rooms to tell” the rooms that need to be told. “Question sets” says whether any team gets a set it has already played. **Later stages** lists the lines of later stages the plan would make out of date; none stops you from applying it. Press the plan's apply button to apply it, or **Keep the schedule as it is** to change nothing. The plan becomes a new revision.

!!! screenshot "director-schedule-replan"
    The Re-plan window with the Fresh and Patch plans side by side and the matches that change.

After a re-plan, the band “Waiting for a re-plan” says what is left to do: some matches may have no place yet. “Preview the re-plan” opens the window again, and “Open Print and export” opens Print and export, to print the sheets that changed. The tile “Needs you” lists the later stages that still need a fix, and says whether it stops the morning.

## Printing, and Kiosk {#print}

To print the schedule, open Print and export from the menu: see [Printing](printing.md).

When a re-plan moves a match to another room, “Announce the room changes on Kiosk” puts the changes on the Kiosk screens. The band says until when it is offered. Once it is on, the band says since when, and “Take it off Kiosk” removes it. It also comes off by itself at the time the band shows.

## Days and rounds {#days-rounds}

The tab **Days and rounds** plans each day of the event: when its rounds start and where its breaks fall. An event has at most a few days, each with its **Label** and date. Press **Add a day** to add one: choose its date on the calendar, then press “Add day”. “Delete” on a day removes it, and only when it holds no match. The days can also be added on [Event details](setup.md#details).

A day can be planned two ways. The first is by hand: a table of rounds, each with a **Label**, a time it **Starts at**, a **Length** and a time it **Ends at**. Press **Add a round** to add a row and **Add a break** to add a row that holds no match. A round that runs into the next one shows a warning, and the schedule saves anyway.

!!! screenshot "director-schedule-days"
    The Days and rounds tab with a day planned by hand: its table of rounds and breaks.

The second way is by time. Press **Plan this day by time** on a day, and Director lays the rounds itself. The settings are in a tile for the day:

- **First round** is when the first round starts.
- **Round length** is how long a round takes, in minutes.
- **Finish by** is the time the day should end. A line says “Fits” or “Runs over”, and by how many minutes.
- **Breaks** lists the breaks of the day, such as a devotional, lunch or dinner. Each break has a name, a time, a length and how far it can move to sit at a round break. “Add a break:” offers the usual ones.

!!! screenshot "director-schedule-timed"
    A day planned by time: the day settings, its breaks, and the rounds that follow from them.

When a day runs over, Director lists the ways to finish it. One click puts a fix on the draft, fixes stack, and nothing is kept until you press **Save**. Press **Remove day** to take a timed day out of the event.

Nothing you change on this tab is kept until you press **Save**. While there are changes, the bar at the foot says “Unsaved changes”; press **Discard changes** to put the tab back the way it was. When everything is kept, it says “All changes saved”. If you leave the tab with changes, Director asks “Leave with unsaved changes?”. Press “Keep editing” to stay, or “Discard and leave” to drop them.

### Plan by day and division {#pins}

When the event has more than one day and some stages, the tile **Plan by day and division** lists each stage with the day it **Starts on**, its **Rounds** and its **Times**. A stage starts on the day it is pinned to, or later. Choose “Any day” to let Director decide. Rounds fill each day up to its finish-by, then go on to the next day.

!!! screenshot "director-schedule-pins"
    The Plan by day and division tile, with a stage pinned to the second day.

### Plan by division {#plan}

With two or more divisions and a day planned by time, the tile **Plan by division** shows under that day and says how the rooms are shared. It lists each **Division** with its **Teams**, **Matches a team**, **Rooms**, **Rounds** and when it **Ends**. Choose “Split by division” to give each division its own rooms, or “Every division shares every room”. “Use the proposal” takes the split Director suggests. Saving makes one room group per division, marked “Made by Director”; room groups you made stay as they are.

!!! screenshot "director-schedule-plan"
    The Plan by division tile with the split proposed for two divisions.

## Officials and helpers {#officials}

The tab **Officials & Helpers** says who does which job in each room and round. The grid **Officials by room and round** has a place for the **Quizmaster**, the **Scorekeeper**, the **Content judge** and the **Room runner**. The rooms come from [Event details](setup.md#details), and the officials from the season's list.

1. Under **Put an official in a room**, pick the **Job**, the **Official**, the **Room** and the **Round**, then press **Put in room**. A content judge or a room runner can take all rooms, and every job can take all rounds. A round of its own replaces the all-rounds official for that round only.
2. **Who is put where** lists what you have done. Press **Delete** on a line to take it away.

A warning mark on the tab says that one person is put in two rooms in the same round.

The officials marked as helpers are listed under **Helpers**. They join with the Event Code, and you allow each one; see [Helpers](helpers.md). **Phones for the day** shows the phones of the officials in rooms and of the helpers. A phone is never kept for an official under 18.

## Keys {#keys}

- ++tab++ moves between the toolbar, the cards and the buttons, and ++enter++ picks a card up or puts it down.
- ++arrow-up++, ++arrow-down++, ++arrow-left++ and ++arrow-right++ move between seats when you place a team.
- ++delete++ clears a seat.
- ++esc++ puts a card down or closes a window and changes nothing.
- ++ctrl+k++ finds any command by name.

## See also {#see-also}

- [Stages](stages.md)
- [Event setup and Event details](setup.md)
- [Teams and quizzers](teams.md)
- [Check-in](checkin.md)
