# Home

Home is where an event starts and where its day is run. Before the event it lists the seven steps of getting ready. Once the hub is running it also shows the day: today's rounds, the rooms, what needs you, and what waits to go to the rooms.

## What you can do here {#what}

- See how far along the event is, and jump to the screen for the next step.
- Watch the day: which round is on, how each room is doing, and what needs your decision.
- Close the event when the last result is in, on [Wrap-up](wrapup.md).
- See what waits for internet in the outbox.

## Getting ready {#getting-ready}

The steps of getting ready are marks on the entries of the current event in the menu. Each step has a mark, what it holds now, and the entry that opens the screen that does it:

- **Event setup** (the rooms, on Event details, and at least one division, on Stages)
- **Teams** (each team in a division, with its quizzers)
- **Stages** (each division's stages, such as a round robin)
- Days and rounds, on the entry **Schedule** (each day's first start, and the rounds the stages need)
- **Check-in** (mark each team here)
- **Schedule** (generate the matches, then print the room sheets)
- **Standings** (read each result file a room saved; the standings update)

The marks are “Done”, “Next” (the first step that is not done) and “Waits on” the step before it. A step marked “Runs over” shows in gold on Days and rounds when the plan ends past the day's end. It does not hold the next step; the line under the steps says which step is still next.

!!! screenshot "director-home-getting-ready"
    The Home screen with the Getting ready tile: the seven steps, each with its mark, what it holds and its button.

Press the entry of a step in the menu to open its screen. A step with a missing part opens where it is done: for example Event details when there are no rooms yet, Stages when there is no division yet, and Schedule at Days and rounds when the rounds are missing.

## The day {#day}

While the hub runs, Home also shows these tiles above Getting ready. They go away when the hub stops.

!!! screenshot "director-home-day"
    The Home screen on event day, with the Today, Rooms, Needs you and Waiting for the rooms tiles.

- **Today** shows the date and the day's rounds. Each round says its start and end and how many matches it holds, and is marked “Now”, “Next”, “Done” or “Later”. With no rounds set for the day, it says “No rounds”.
- **Rooms** shows a card for each room with how it is connected, its match, and what package it holds. Press **Rooms** in the menu to go to the Rooms screen.
- **Needs you** lists what only you can decide, and says “Nothing needs you” when the list is empty. It is explained below.
- **Waiting for the rooms** says how many messages wait to go to the rooms.

### Needs you {#needs-you}

A row appears in **Needs you** when a room is behind, or when a result or a ruling needs your decision:

- A room that is online but behind the schedule has the button “Send the package to” the room's name. A room that works only by drive says it gets the package on the courier's drive.
- A room that holds a package from before its question sets changed plays the old questions until it gets the new one. Press “Send the package to” the room's name, also when the room is not connected. The row then says that the new package is waiting to go. See [Rooms](rooms.md#old-questions).
- A result a room sent for a match that a re-plan moved is kept for you. Press “Count” to count it, “Set aside” to keep it out of the standings, or “Re-plan” to open the re-plan for that match.
- A result that arrives after the event is closed waits whole. Press “Enter as correction” to enter it as a correction.
- A result for a match a re-plan took out counts toward nothing. Press “Got it” to take it off the list. A result kept from another room offers “Count this one”, and one kept because its match was recorded as forfeited offers “Use the room's result”. Each asks first.
- A room that asks to play a match out of order, or whose clock can't be trusted, shows with “Allow”. The room opens the match once. The “Allow log” lists every Allow. See [Rooms](rooms.md#allow).
- When the head table entered a ruling by hand and the room's own ruling differs, “Open the match” opens the match record on its protests.
- Two computers that joined one room from the courier's drive show their “Key check” numbers. Director took neither; read the numbers, and take the wrong computer's join file off the drive.
- A room that kept results Director no longer takes says so, with “Got it”.

Each row goes by itself when the thing it names is settled.

## Close of event {#close}

You close the event on **Wrap-up**, in the tile **Close of event**. See [Wrap-up](wrapup.md#close). A closed event can be reopened there.

## Outbox {#outbox}

The **Outbox** count at the top of the window, and the entry of the same name in the menu, open the outbox. Its screen says whether this computer is online and how many items wait for internet, for example “Online · nothing waits”.

!!! screenshot "director-home-outbox"
    The Outbox tile on Home, with its line and the What waits for internet button.

## License ends soon {#license}

From 30 days before your license ends, Home and Events show the band “License ends soon”, with the day it ends. Press “Account” to renew, or “Dismiss” to hide it until Director next starts. See [Your account](account.md).

## The update band {#update-band}

When the hub stops while an update waits, one band shows on every screen: “The hub stopped.” It says that Director can install the new version now, because no room or helper relies on this computer. It comes once for each stop. The band only says so; **Install and restart** is in Settings. Press **Dismiss** to close the band. See [Settings](settings.md#updates).

!!! screenshot "director-home-update-band"
    A screen with the update band: The hub stopped, Director can install now, and a Dismiss button.

## Keys {#keys}

- ++ctrl+k++ opens the command search, which finds any screen or command by name.
- ++f1++ opens the help for the screen you are on.

## See also {#see-also}

- [Getting started](getting-started.md)
- [Events](events.md)
- [Settings](settings.md)
- [Your account](account.md)
- [Keys](keys.md)
