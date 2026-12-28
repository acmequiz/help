# Events

**Event Schedule**, in the **Season** group of the menu, lists the events on this computer. From here you make a new event, open one, copy one, save one for support, and take events off this computer. The cloud copy of your events, taking over from a failed hub, restoring after a lost computer, joining as a helper and closing an event start from here or from the menu.

## What you can do here {#what}

- Make a new event: blank, or copied from one on this computer.
- Open an event you made before.
- Save an event as one file for ACME support.
- See and delete your seasons and events in the cloud copy.
- Restore a season, and then its events, on a new computer.
- Take finished events off this computer, and bring one back.
- Take over as the hub when the hub computer fails, ready a second computer for that, or join an event as a helper.
- Close an event when the last result is in.

## The events list {#events-list}

The **Season** box above the list picks whose events show: an open season, one under **Past seasons**, or **Events not in a season**. Each row shows the event, its **Date**, its **Place**, its **State** and whether it is **On the site**.

!!! screenshot "director-events-list"
    Event Schedule with the Season box, two events in the list, and the New event and Remove events buttons at the top.

Each row has these buttons:

- **Open** opens the event on its next step. It is off when the event's folder cannot be found; the row then says “Folder not found”.
- **Details** opens the event's details: its name, days and rooms. See [Event details](setup.md#details).
- **Export for support** saves the event as one file. See [Export for support](#export).
- **Delete** deletes the event from this computer, and from the cloud copy when it has one. See [Delete an event](#delete-event).
- **Save photos** saves the event's photos to a folder you choose.

An event you restored from the cloud copy shows “Restored”, and one that was made just now shows “New”.

An event that was deleted from the cloud reads “Deleted from the cloud; this event no longer syncs.” Its row then also has **Upload again**, which puts it back in the cloud copy as a new event. The window asks first, and says that it counts toward your 20 new events in 30 days.

Before an event has ever been made, a card above the list, “Before your first event”, asks you to protect the names on this computer. See [Getting started](getting-started.md#first-event).

## Start from {#start-from}

Press **New event** to open the window. Its first part is **Start from**, with three cards:

- **Its listing on the community site** fills in the name, days and venue once, and brings the registered teams. This card is off for now, and says so on the card.
- **Copy an event on this computer** starts from an event you made before. It is off until an event on this computer can be copied.
- **Blank** starts empty. You enter the teams by hand.

Pick one card. The window keeps your choice while you fill in the details.

## New event {#new-event}

!!! screenshot "director-events-new"
    The New event window, with the three Start from cards and the Details below them.

Under **Details**, fill in:

- **Event name**, for example Spring Tournament.
- **Organization**. It says None for now.
- **First day**.
- **Days**: how many days the event runs. A copy takes its days from the event it copies, so this box is not there for a copy.
- **Venue**.
- **Time zone**. It starts as this computer's time zone.

**Event folder** says where the event is kept. Director names the folder from the event's name and first day, and keeps it in your Documents folder. When a cloud drive copies Documents or the home folder, it says so and suggests a folder that no cloud drive copies, because the names of quizzers go in the folder. Press **Choose folder** to pick another one, or **Use the suggested folder** to go back. The folder must be empty.

**Create event** stays off until the window has the event name, the first day and the venue. A line under the button says which of them is missing. Press **Cancel**, or ++esc++, to close the window and make nothing.

The event is made on this computer, and opens on its next step. Its name, days and rooms can be changed later on [Event details](setup.md#details), and its teams on [Teams and quizzers](teams.md).

## Copy {#copy}

!!! screenshot "director-events-copy"
    The New event window with the Copy card chosen, showing Copy from, and the Keeps and Drops lists.

Choose **Copy an event on this computer**. Under it, **Copy from** lists the events on this computer. Pick the one to copy. The window shows what comes along and what does not:

- **Keeps**: rooms and room groups, the rounds of each day, divisions and their stages, and the rules.
- **Drops**: teams and quizzers, quizmaster names, check-ins, scores and standings, question sets, and photos and the article.

Give the copy its own name, first day and venue under **Details**, then press **Create event**. Copying needs the Director license; see [Your account](account.md#license).

## Export for support {#export}

Press **Export for support** on an event's row. The window saves the event as one file you attach to a message to ACME support. Nothing is sent from here, and it works without internet.

!!! screenshot "director-events-export"
    The Export for support window, with the lists of what the file holds and leaves out, and the Quizzers' names switch.

**This file holds** the setup, the teams and quizzers, the schedule, the check-ins and results, and what people typed in notes. **It leaves out** photos, question text, quizmaster names, the codes and the event key, and sign-in details.

Under **Quizzers' names**, choose **Left out** or **Included**. Left out is the default: each quizzer is “Quizzer 1”, “Quizzer 2” and so on. Turn names on only when the problem is about one person. With names included, last names and the names of quizmasters and helpers are still swapped for “a person”.

Press **Save file** and choose where to save it. When it is saved, the window says **Saved.** and where the file is. Press **Save again** for another copy, and **Done** when you are finished. **Cancel** closes the window and saves nothing.

## Your events in the cloud {#cloud-events}

A signed-in director's events are kept in a cloud copy as they change. To see them, choose **Your events in the cloud** in the Account menu. It needs internet. See [Your account](account.md#account-menu).

!!! screenshot "director-events-cloud"
    The Your events in the cloud window, with a table of events and a Delete button on each row.

The table shows each event's **Event**, **Dates**, **State**, **Last synced**, **Size**, and whether it is **On this computer**. Above it, the table **Seasons** shows your seasons in the cloud copy, with how many events each one has there. Once a year, the window opens by itself with a line that asks you to delete what you no longer need. Press **Done** to put it away for a year.

A season's cloud copy has a size limit. When it is full, a change can take a person's phone, email or whole record off the copy until there is room. Nothing is lost on this computer.

Press **Delete** on a row to delete the cloud copy of that event. The window asks first:

- Only the cloud copy goes. A computer that holds the event keeps its own copy, which stops syncing and reads “Deleted from the cloud”.
- What the community site published stays there until you withdraw it.
- Restore will not find the event again if no computer of yours holds it.

Press **Delete from the cloud** to go ahead, or **Keep it** to change nothing. Press **Close** when you are done.

**Delete** on a season's row deletes the cloud copy of the season and the copies of its events. It needs a sign-in from the last 10 minutes. If this computer has the season, it keeps the season and its events, and they stop syncing. If no computer has it, nothing can restore it after that.

## Delete an event {#delete-event}

Press **Delete** on an event's row. The window **Delete an event** says what goes: the event and everything in it leave this computer, photos go for good except those in a published article, and the cloud copy is deleted too when there is one. With no internet Director cannot check for a cloud copy, and says so. An event that is open cannot be deleted; close it first. Press **Delete** to go ahead, or **Cancel** to keep it. Director checks some things before it removes anything; see [What Director checks first](#before-removing).

## Delete a season {#delete-season}

Delete a season when you no longer need anything in it. It cannot be undone. The window lists what goes before you press the button. Director also [checks some things first](#before-removing).

- From this computer: the season with its churches, quizzers, officials, contacts and fee, and its events with their results and photos.
- From the cloud: the season's cloud copy and those of its events. That goes first. If the cloud copy can't be deleted, nothing is deleted.
- What the community site published stays there until you withdraw it.

Deleting the cloud copy needs internet and a sign-in from the last 10 minutes. With no internet, a season that has a cloud copy can't be deleted; a season that never went up to the cloud can.

If you restored the season on another computer, its cloud copy belongs to that computer. Then the season goes from this computer only, and the window says so.

## Remove events from this computer {#remove-events}

When an event is finished and complete in the cloud copy, you can take it off this computer to free space. The cloud copy stays, and Restore brings the event back.

Press **Remove events…** at the top of **Event Schedule**. When the season's last event is over, a band on the screen offers the same window.

!!! screenshot "director-events-remove"
    The Remove events from this computer window, with a row for each event and the What happens box.

Check the events to take off. An event that is not complete in the cloud copy yet shows “Not offered”, and cannot be removed. The box **What happens** says: the checked events leave this computer, the cloud copies stay, and Restore from the cloud brings an event back, without photos. A backup drive that is not plugged in is cleared of these events the next time it is plugged in.

Under **Photos**, choose a folder to save the photos in first, or choose to delete them without saving. Deleted photos can't be brought back. Photos in a published article stay with the article.

Press the button at the bottom, which reads “Remove 2 events from this computer” with the number you checked. **Cancel** closes the window and removes nothing. Director [checks some things first](#before-removing). The Account menu also has **Sign out and remove my events from this computer**, which removes every event and your question pools; see [Your account](account.md).

## What Director checks first {#before-removing}

Delete an event, Delete a season, Remove events and Sign out and remove check the events before they take anything away. When one can't go ahead, nothing is removed and Director says why.

- A match is being played in the event. End the match first.
- A hidden quizzer may still be on the community site. Open the event once so that the change can go, then try again. If Director can't make sure that the name is off the site, pressing the button again goes ahead anyway, and a hidden name may then stay on the site.
- Reporter is still on for phones. Director turns it off as the last step. If it can't, it says what to do: sign in, sign in as the person who turned it on, check the internet connection, open the event once, or close anything that has the event's files open. If Director can't make sure, for example because another computer took over the event, pressing the button again goes ahead, and phones may then still send pictures until the event is over. An event that is over needs nothing.
- Some of the event's files can't be removed. Close anything that has them open and try again. The event stays on the list under its name, and trying again finishes the job.
- In Remove events, an event whose photos can't be read says so on its row and can't be checked. When none can be removed, the window says so and each row says why. If photos were saved before a refusal, Director says how many and where.
- You moved an event's files to another folder. Its row says they are not where they were. Removing it only takes it off the list, and your files stay where you put them.

## Take over as hub {#take-over}

Use this when the hub computer fails during an event. This computer runs the event from the backup drive instead. Only the event's director can take over, in one of two ways: by signing in, which needs internet (a phone's hotspot works), or on a computer that was readied for this event, which takes over with no internet.

Choose **Take over as hub** in the menu, under **This computer**, or find it with ++ctrl+k++. It works with no event open, and it is not in the menu once an event is open.

!!! screenshot "director-events-take-over"
    The Take over as hub window on its first step, with the list of backup drives and the Next button.

1. **Backup drive**. Plug in the drive with the event's backup. Director looks for it every few seconds, and lists each event it finds. Pick the drive, then press **Next**.
2. “Sign in”. Director checks your sign-in. When it asks, sign in again with your ACME account; Director emails you a code. With no internet, a readied computer goes on without signing in, and Director says so the next time it starts signed in. A backup made before the hub's takeover key changed opens nothing: use a drive the hub has written since.
3. “Take over”. The window says what taking over does: this computer becomes the hub from the copy on the drive, a new hub term starts, rooms reconnect by themselves with the Event Code, helpers reconnect too, and Director's time becomes this computer's clock. If the old hub still answers on the network, the window says so: it may be working again, so you may not need to take over, and taking over cuts it off. When this computer can't check the old hub, the window asks you to close Director there first, or both would act as the hub. Press “Become the hub” to go ahead.

When it is done, the window says “You are the hub”, and the event is open on this computer. Press “Back” to go to the step before, or **Cancel** to stop.

### Ready a second computer {#ready}

Do this before the event, on the second computer:

1. Plug in this event's backup drive.
2. Open **Take over as hub** and pick the drive.
3. Press **Ready this computer** and sign in as the director.

The window then says until when the computer is ready. A computer that has joined the event as a helper can't be readied, and the hub must have reached the cloud copy once. [Backup and takeover](backup.md#ready) lists the readied computers, and there you can remove one.

### The email after a takeover with no internet {#takeover-mail}

When a computer takes over your event with no internet, Director emails you, saying which computer it was and when. The email comes only once that computer goes online signed in as the director, so a computer that is kept offline sends no warning. If it was you or your team, there is nothing to do. If not, remove that computer on [Backup and takeover](backup.md#ready), answer “Yes” when Director asks if it was lost or stolen, restore the event, and change the password of the email or Google account you use for your ACME account.

## Restore from the cloud {#restore}

Use this after a lost computer, or on a new computer. It brings a season or an event back from the cloud copy. You must be the director, signed in, with internet. It works with an ended license. On the event day, the backup drive is faster: see [Take over as hub](#take-over).

Choose **Restore from the cloud** in the menu, under **This computer**, or find it with ++ctrl+k++. It works only with no event open on this computer. When you are signed out, the Sign in window comes first.

When you sign in on a computer that has no season, and your cloud copy holds one, Event Schedule shows a line that offers to restore it. Press **Restore from the cloud…** to open the window, or “Not now” to put the line away until your next sign-in.

### Restore a season {#restore-season}

1. On the step **Pick a season or an event**, pick the season under **Seasons**, then press **Next: what comes back**.
2. Read the three boxes.
    - **Comes back**: the season's fee, event ladder and rules, its churches, its quizzers with a first name and last initial, and its officials and contacts with their phones and emails.
    - **Doesn't come back**: its events (you restore each one after the season), quizzers' full last names, pairs you reviewed, the season's article and photos, hidden quizzers, churches you joined, the organization, and Payment required.
    - **Changes**: the other computer is shut out. The season's lists no longer sync from it, and what it did not send before now stays there.
3. Press the button that reads Restore with the season's name. Keep Director open until it finishes.

When it is done, the window says how many of the season's events are in the cloud copy and not on this computer. Press “Pick an event to restore” to bring one back, or close the window and do it another day.

### Restore an event {#restore-event}

If the event's season is not on this computer, the window offers **Restore the season first**. The event then goes back into its season. If you restore the event alone, Director puts it in a season on this computer by its year, without the season's churches, quizzers and contacts.

!!! screenshot "director-events-restore"
    The Restore from the cloud window on its first step, with the table of events in the cloud copy.

1. **Pick a season or an event**. The table **Events** lists your events in the cloud copy that are not on this computer. The next event that is still to come is picked first. Deleted events are not listed, and an event that was never uploaded can't be restored. Press **Next: what comes back**.
2. **What comes back**. Three boxes. **Comes back** lists the setup, the teams and quizzers with each team's payment mark, the schedule and scores so far, the question sets as question ids, and the article draft. **Doesn't come back** lists photos, lobby screen picks, helpers and notes to rooms, and full last names, quizmasters' names, and which helper marked a payment. **Changes** says that there is a new Event Code, a new package for the rooms and a new backup drive, and that the lost computer is shut out. Press the button that reads Restore with the event's name, or **Back** to change the pick.
3. **Restore**. Keep Director open until it finishes. It lists each part as it is done.

When it is done, the window says what to do next: print the new director's sheet, check the rooms, sync the question sets before the day, and so on. The new Event Code is on the new sheet: a room, a helper or a Kiosk that joins from now on enters it. Until this computer writes over the old backup drive, that drive can still be used for a takeover, full last names included, so keep it safe or wipe it. Press “Open the event”, or “Restore another event”. **Cancel** works on every step before the last.

The window also names matches that should have been played and have no result in the cloud copy, for example “No result here: matches 1 and 4.” A match is named when its round is over, or when a later match in the same room has a result. A match that was called off isn't named: a final that plays only if needed, a match a forfeit decided, and a match a team's withdrawal left with fewer than two teams. In an event with no round times, every match with no result is named, once the first day has come or any result is in the copy. The copy can't tell whether a named match was played. If one was, the first computer or its result file has the result: read a result file on [Standings](standings.md#read-file).

## Officials and contacts on another computer {#season-away}

An event can be open on a computer that does not have its season, for example when you restored the event without the season. Then **Officials** and **Contacts** show the names but no emails. What you change reaches the season when this event next opens on the season's computer.

- Leave an email blank to keep the one the season has.
- Erasing a person erases them from this event now, and from the season when this event next opens on its computer.
- Changes made in this event on another computer that could not be applied are listed under “Changes not applied”, with no phone or email. Press “Add” to add the person, and type the phone and email again, or press “Discard” to leave the season as it is.
- Officials are put in rooms on the computer that has the season.
- A contact can't be added when no team in the event names a church of the season.

## Close the event {#close}

Close the event when the last result is in. Open **Wrap-up**, find the tile **Close of event**, and press **Close the event**. The tile shows only once the event is running on this computer.

!!! screenshot "director-events-close"
    The Close the event window, with What closing does on the left and Before you close on the right.

**What closing does** says: rooms clear their questions and Bible text now, and the schedule, check-in, results and notes lock. Only corrections, each with a reason, and protest rulings can change the event after that. A result a room sends later waits in Needs you, and you can enter it as a correction. The event stays on this computer until you delete it.

**Before you close** lists each check: protests that wait for a ruling, matches not played, results that wait for your decision, stages held back, and anything waiting in the outbox or not yet on the backup drive. A protest that waits for a ruling turns the button off until it is ruled. Every other check that fails is a warning, and you can still close. Read them first; see [Wrap-up](wrapup.md#before-close).

You can reopen a closed event from **Wrap-up**; see [Wrap-up](wrapup.md#reopen). Corrections stay possible from each match record. Press **Close the event** to close, or **Cancel** to change nothing.

## Join as a helper {#join-as-helper}

Use this on a second computer at the event to help with check-in. No account is needed. Choose **Join as a helper** in the menu, under **This computer**, or find it with ++ctrl+k++. It works only with no event open on that computer. This computer must be on the event's network, the one the rooms use.

!!! screenshot "director-events-join"
    The Join an event as a helper window, with the hubs on this network, the Event Code and the name box.

1. Under **Hubs on this network**, tap the hub for your event. Each one shows its hub check, a number you can compare with the director's sheet. If no hub is listed, type **The hub's address** from the director's sheet or the hub's [Helpers](helpers.md) screen, like 192.168.1.20.
2. Type the **Event Code**, the one the rooms use, in its six boxes (you can paste it, with or without the space), and **Your name, for the log**: your first name and last initial.
3. Press **Join**. The window then says “Waiting for the director” and shows a number. Show it to the director, who taps it on the hub's [Event Code page](helpers.md#event-code).

The window says what is wrong if it cannot join, for example when the director did not allow this computer or no one answered in time. Join again in that case. Press **Cancel** to stop.

## See also {#see-also}

- [Getting started](getting-started.md)
- [Your account](account.md)
- [Org events](org-events.md)
