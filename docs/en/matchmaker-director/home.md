# Results

Results is where an event's day is run. Open it with **Results** in the menu, in the **Current event** group. While the hub runs it shows today's rounds, the rooms, what needs you, and what waits to go to the rooms. Under that is the list of rooms, described on [Rooms](rooms.md).

## What you can do here {#what}

- Watch the day: which round is on, how each room is doing, and what needs your decision.
- Send a room its package, and set how a room works. See [Rooms](rooms.md).
- See how far along the event is, by the marks in the menu.
- Close the event when the last result is in, on [Wrap-up](wrapup.md).
- See what waits for internet in the outbox.

## Getting ready {#getting-ready}

The steps of getting ready are marks on the entries of the **Current event** group in the menu:

- **Event setup**: the rooms, which you add on [Event details](setup.md#details), and at least one division, which you add on [Stages](stages.md).
- **Teams**: each team in a division, with its quizzers.
- **Stages**: each division's stages, such as a round robin.
- **Schedule**: first each day's first start and the rounds the stages need, on its **Days and rounds** tab, then the matches and the room sheets.
- **Check-in**: mark each team here.
- **Results**: every match has its result. Rooms send results, and a saved result file is read on [Standings](standings.md#read-file).

A green check means done. A gold ring marks the next step; point at it to see what is still missing. A gray lock means the step waits on one before it. When every step is done, the ring is on **Wrap-up**: close the event.

A day that runs past its finish-by time is marked “Runs over” on **Days and rounds**. It does not hold the next step.

!!! screenshot "director-home-getting-ready"
    The menu of an open event, with a green check, a gold ring and a gray lock on its entries.

Press an entry to open its screen. When the gold ring stands for the days and rounds, **Schedule** opens on **Days and rounds**.

## The day {#day}

While the hub runs, Results shows these tiles at the top. They go away when the hub stops.

!!! screenshot "director-home-day"
    The Results screen on event day, with the Today, Rooms, Needs you and Waiting for the rooms tiles.

- **Today** shows the date and the day's rounds. Each round says its start and end and how many matches it holds, and is marked “Now”, “Next”, “Done” or “Later”. With no rounds set for the day, it says “No rounds”.
- **Rooms** shows a card for each room with how it is connected, its match, and what package it holds. The list of rooms lower down has the buttons; see [Rooms](rooms.md).
- **Needs you** lists what only you can decide, and says “Nothing needs you” when the list is empty. It is explained below.
- **Waiting for the rooms** says how many messages wait to go to the rooms.

Until the hub runs, the lower part says “The hub isn’t running”, with the button “Start the hub”. See [Rooms](rooms.md#hub).

### Needs you {#needs-you}

A row appears in **Needs you** when a room is behind or asks for something, or when a result or a ruling needs your decision:

- A room that is online but behind the schedule has the button “Send the package to” the room's name. A room that works only by drive says it gets the package on the courier's drive.
- A room that holds a package from before its question sets changed plays the old questions until it gets the new one. Press “Send the package to” the room's name, also when the room is not connected. The row then says that the new package is waiting to go. See [Rooms](rooms.md#old-questions).
- A room that asks to move to another computer shows a number to compare, with “Allow” and “Refuse”. See [Rooms](rooms.md#moves).
- When you send a package to a room whose last match ended more than seven days ago, the row “This package has old match times” asks first, because the room would clear those questions within the hour. Press “Send anyway” or “Cancel”.
- A result a room sent for a match that a re-plan moved is kept for you. Press “Count” to count it, “Set aside” to keep it out of the standings, or “Re-plan” to open the re-plan for that match.
- A result that arrives after the event is closed waits whole. Press “Enter as correction” to enter it as a correction.
- A result for a match a re-plan took out counts toward nothing. Press “Got it” to take it off the list. A result kept from another room offers “Count this one”, and one kept because its match was recorded as forfeited offers “Use the room's result”. Each asks first.
- A room that asks to play a match out of order, or whose clock can't be trusted, shows with “Allow”. The room opens the match once. The “Allow log” lists every Allow. See [Rooms](rooms.md#allow).
- When the head table entered a ruling by hand and the room's own ruling differs, “Open the match” opens the match record on its protests.
- Two computers that joined one room from the courier's drive show their “Key check” numbers. Director took neither; read the numbers, and take the wrong computer's join file off the drive.
- A room that kept results Director no longer takes says so, with “Got it”.
- After a restore, results can wait before they go to the community site. The row then has “Open Publish”; see [After a restore](publish.md#after-restore).

Each row goes by itself when the thing it names is settled.

## Close of event {#close}

You close the event on **Wrap-up**, in the tile **Close of event**. See [Wrap-up](wrapup.md#close). A closed event can be reopened there.

## Outbox {#outbox}

The **Outbox** count at the top of the window, and the entry of the same name in the menu, open the outbox. Its screen says whether this computer is online and how many items wait for internet, for example “Online · nothing waits”.

!!! screenshot "director-home-outbox"
    The Outbox count at the top of the window, and the Outbox screen it opens.

## License ends soon {#license}

From 30 days before your license ends, Event Schedule and every screen of an open event show the band “License ends soon”, with the day it ends. Press “Account” to renew, or “Dismiss” to hide it until Director next starts. See [Your account](account.md).

## The update band {#update-band}

When the hub stops while an update waits, one band shows on every screen: “The hub stopped.” It says that Director can install the new version now, because no room or helper relies on this computer. It comes once for each stop. The band only says so; **Install and restart** is on the **Updates** page of Settings. Press **Dismiss** to close the band. See [Settings](settings.md#updates).

!!! screenshot "director-home-update-band"
    A screen with the update band: The hub stopped, Director can install now, and a Dismiss button.

## Keys {#keys}

- ++ctrl+k++ opens the command search, which finds any screen or command by name.
- ++f1++ opens the help for the screen you are on.

## See also {#see-also}

- [Getting started](getting-started.md)
- [Rooms](rooms.md)
- [Wrap-up](wrapup.md)
- [Events](events.md)
- [Settings](settings.md)
- [Your account](account.md)
- [Keys](keys.md)
