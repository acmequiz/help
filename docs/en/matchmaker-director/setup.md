# Event setup

Event setup is where you describe the event: its name and venue, its days and rounds, its rooms, and the divisions that play in them. Most of it is done once, before the day. You can come back and change it any time before a match is played.

## What you can do here {#what}

- Name the event and say where and when it is held.
- Set the defaults a new stage starts from.
- Add the days of the event, with their rounds and breaks, by hand or by time.
- Add the rooms, and put them into room groups.
- Add the divisions, and say which rooms and rules each one uses.

## The five tabs and the save bar {#tabs}

The screen has five tabs: **Details**, **Days and rounds**, **Rooms**, **Room groups** and **Divisions**. Use ++left++ and ++right++ to move between them. A small gold mark on **Days and rounds** says a day has a warning.

!!! screenshot "director-setup-tabs"
    The Event setup screen with its five tabs, the Details tab open, and the save bar at the foot.

Nothing you change on a tab is kept until you press **Save**. While there are changes, the bar at the foot says “Unsaved changes”; press **Discard changes** to put the tab back the way it was. When everything is kept, it says “All changes saved”. If you leave a tab that has changes, Director asks “Leave with unsaved changes?”. Press “Keep editing” to stay, or “Discard and leave” to drop them. Save is off while something on the tab cannot be saved, and the bar says why.

## Details {#details}

The tile **Event** holds the **Event name**, the **Venue**, the **Time zone** and the **Organization**. Choose “None” for an event that belongs to no organization. The tile **Days** lists the days of the event; press **Go to Days and rounds** to change them.

!!! screenshot "director-setup-details"
    The Details tab with the Event tile, the Days tile and the Event folder tile.

The tile **Event folder** shows the **Folder** the event was saved in when it was made. Director writes to it at once on every change. **Show in folder** opens the folder in Windows Explorer with the event's file picked out. If the folder is not where it was, the tile says **Folder not found** instead; if Windows cannot open it, Director says it could not show the folder, and you can press the button again.

### Tournament defaults {#defaults}

The tile **Tournament defaults** holds the choices a new stage starts from. A stage can still change any of them for itself on [Stages](stages.md). Each row shows its value and where it comes from: the rules, or this event.

- **Seed by** is what a stage's teams are ranked by when they come from an earlier stage: the win and loss record, the average, or the placement points.
- **What a win is** says what counts as a win in a match of three or four teams: a first place only, or every team a team finishes ahead of.
- **Out after** is how many losses put a team out of an elimination stage.
- **Series to** is how many wins end a series.

A row you change shows “Changed for this event”, with a button “Use the rules’ value” to bring it back. Press “Save the defaults” to keep your choices. If some stages are not generated yet and hold the old value, Director lists them and asks whether to change them too. A stage that has matches always keeps its own values, and a change here never reseeds it.

!!! screenshot "director-setup-defaults"
    The Tournament defaults tile, with its rows and the tile Where these go beside it.

The tile **Where these go** explains who is touched by a change: **New stages** start with the values, **Stages not generated yet** are asked first, **Generated stages** keep their own values, and **The rules** stay as they are.

## Days and rounds {#days}

An event has at most a few days, each with its **Label** and date. Press **Add a day** to add one: choose its date on the calendar, then press “Add day”. “Delete” on a day removes it, and only when it holds no match.

A day can be planned two ways. The first is by hand: a table of rounds, each with a **Label**, a time it **Starts at**, a **Length** and a time it **Ends at**. Press **Add a round** to add a row and **Add a break** to add a row that holds no match. A round that runs into the next one shows a warning, and the schedule saves anyway.

!!! screenshot "director-setup-days"
    The Days and rounds tab with a day planned by hand: its table of rounds and breaks.

The second way is by time. Press **Plan this day by time** on a day, and Director lays the rounds itself. The settings are in a tile for the day:

- **First round** is when the first round starts.
- **Round length** is how long a round takes, in minutes.
- **Finish by** is the time the day should end. A line says “Fits” or “Runs over”, and by how many minutes.
- **Breaks** lists the breaks of the day, such as a devotional, lunch or dinner. Each break has a name, a time, a length and how far it can move to sit at a round break. “Add a break:” offers the usual ones.

!!! screenshot "director-setup-timed"
    A day planned by time: the day settings, its breaks, and the rounds that follow from them.

When a day runs over, Director lists the ways to finish it. One click puts a fix on the draft, fixes stack, and nothing is kept until you press **Save**. Press **Remove day** to take a timed day out of the event.

### Plan by day and division {#pins}

When the event has more than one day and some stages, the tile **Plan by day and division** lists each stage with the day it **Starts on**, its **Rounds** and its **Times**. A stage starts on the day it is pinned to, or later. Choose “Any day” to let Director decide. Rounds fill each day up to its finish-by, then go on to the next day.

!!! screenshot "director-setup-pins"
    The Plan by day and division tile, with a stage pinned to the second day.

### Plan by division {#plan}

With two or more divisions and a day planned by time, the tile **Plan by division** shows under that day and says how the rooms are shared. It lists each **Division** with its **Teams**, **Matches a team**, **Rooms**, **Rounds** and when it **Ends**. Choose “Split by division” to give each division its own rooms, or “Every division shares every room”. “Use the proposal” takes the split Director suggests. Saving makes one room group per division, marked “Made by Director”; room groups you made stay as they are.

!!! screenshot "director-setup-plan"
    The Plan by division tile with the split proposed for two divisions.

## Rooms {#rooms}

The tile **Rooms** lists each **Room** with the **Teams it seats** and its **Quizmaster**, and the **In room groups** it belongs to. Press **Add a room** to add one: it takes a **Room name** and how many teams it seats. Teams it seats is the most teams a match in the room can have, and stages fill rooms up to it. “Delete” removes a room; Director says which groups it leaves and which matches it holds first.

The tile **Quizmasters** is a name only, for the head table: who runs which room. It is never in the room package, on Kiosk, on the site or in the cloud copy, and never in feedback or logs.

!!! screenshot "director-setup-rooms"
    The Rooms tab with the Rooms tile and the Quizmasters tile.

## Room groups {#groups}

A room group is a set of rooms, such as East wing. A division can play in one. The tile **Room groups** lists each group with its rooms, its quizmasters and the divisions that use it. Press **New room group** to make one: it takes a **Group name** and the **Rooms** it holds. A room can be in more than one group, and a group keeps at least one room. “Edit” changes a group, and “Delete” removes one that no division uses; its rooms stay.

A division with no group uses all the rooms. Add rooms on the Rooms tab first.

!!! screenshot "director-setup-groups"
    The Room groups tab with two groups and the group being edited.

## Divisions {#divisions}

A division is a set of teams that quiz against each other, such as Experienced and Novice. Each has its own teams and stages, and shares the event's rooms and rounds. The tile **Divisions** lists each **Division** with its **Rooms**, its **Rules** and its **Teams**. Press **Add a division** to add one. It takes a **Division name**, a room group (or all rooms) and the rules it plays by. A team belongs to one division. “Delete” removes a division only when it holds no team.

When the event has quiz formats, a column “Quiz format” says which questions follow, for example “Questions follow the default format”.

!!! screenshot "director-setup-divisions"
    The Divisions tab with the Divisions tile and the tile that shows the rooms a division plays in.

Pick a division to see the rooms it plays in, and the rules it plays by. Press **Read in plain words** to open the rules, the same window as on [Rules](rules.md).

## Reporter pictures {#reporter}

The Reporter tab lets people at the event send pictures from their phones. A picture waits on the Photos screen until you approve it, and nothing reaches a screen or the site before you do.

- If a picture shows a child in a sexual way, do not forward it or save it, not even to report it. Remove it, block the phone, and contact the authorities.
- When you close the event, Director deletes every Reporter picture you never approved, from the event folder and from the backup drives, and turns Reporter off. Approved pictures stay.
- Save all on the Photos screen saves a Reporter picture as Reporter-1.jpg, Reporter-2.jpg and so on. The file name never holds the sender's name or caption, and no Reporter picture is saved one at a time. Such a file is covered only by its sender's note, the one they agreed to on the Reporter page, so use it only as that note allows.
- The sender's first name and caption stay on this computer. They are never in the cloud copy, an export, feedback or a log.
- The hosting keeps a few days of request logs: the time, the network address of each phone, and the city and postal code worked out from it. ACME never joins them to a picture.
- A picture or name that is deleted in the cloud stays in the hosting's own backups for up to 7 days, then it is gone.
- If Director says the Reporter record on this computer is damaged, turn Reporter on again. It starts with a new code, and the old code ends on the event's last day.

## Keys {#keys}

- ++tab++ moves between the tabs, the fields and the buttons, and ++enter++ presses a button.
- ++left++, ++right++, ++home++ and ++end++ move between the tabs.
- ++esc++ closes a box and changes nothing.
- ++ctrl+k++ finds any command by name.

## See also {#see-also}

- [Stages](stages.md)
- [Schedule](schedule.md)
- [Teams and quizzers](teams.md)
- [Rules](rules.md)
- [Getting started](getting-started.md)
