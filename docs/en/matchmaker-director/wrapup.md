# Wrap-up

Wrap-up is where you finish the event. You check that the results are on the site, see which teams paid, close the event, and read the Tournament summary. If something was wrong, you reopen the event here. It is in the **Current event** group of the menu.

## What you can do here {#what}

- Publish all results at once, while live publishing is off.
- See which teams are marked as paid or waived.
- Close the event, and reopen it to correct results.
- Read the Tournament summary.
- See when Director clears an event that nobody closed.

## Finish the event, step by step {#steps}

1. See that every match has its result, and that each protest has its ruling. On Results, “Needs you” lists what waits for you; see [Results](home.md#day).
2. If live publishing is off, press “Publish all results”.
3. Look over the paid and waived teams, if your event takes payment.
4. Plug in the backup drive, so that it is up to date.
5. Press “Close the event”. Read the list of checks in the window, then press “Close the event” there too.
6. Look at the tile “Close of event”. It says how many rooms have cleared their questions. A room that is not connected clears them when it hears that the event is closed.
7. Read the Tournament summary, and write the event article if you want one.

## Results on the site {#publish-all}

The tile “Results on the site” shows only while live publishing is off. With live publishing on, each finished match goes out by itself; see [Publish](publish.md#live).

Press “Publish all results” to send every stage that has results the site does not have yet. The lines in the tile say where things stand:

- How many stages have results that are not on the site, or that no stage has a finished match yet.
- How many stages wait for internet. Director sends them when the connection is back.
- When the results were published.
- Which stages are held back and not published. Publish a held stage from the [Publish](publish.md) screen.

!!! screenshot "director-wrapup-publish"
    The Results on the site tile with the Publish all results button and its lines.

## Paid and Waived teams {#paid}

The tile “Paid and Waived teams” shows when the event takes payment, or when a team has a payment mark. It counts the paid and waived teams, names them, and says how each one paid: by cash, check or online. It can also show the fees from the paid teams. This is for the director's screen only: nothing from it goes to a helper, a room or the site.

## Close the event {#close}

The tile **Close of event** shows while the hub runs, and always once the event is closed. Close also turns [Reporter](setup.md#reporter) off; if that can't be done now, Director says why. It says **Not yet** with the button **Close the event**, or “Closed” with the time and how many rooms cleared their questions and text. While some rooms have not, “Tell rooms again” tells them once more. “Courier drives” lists the drives used this event. For a drive that is lost, press “Forget this drive”; the list keeps it, marked “Forgotten, not cleaned”. What closing does is in [Events](events.md#close).

You will also see the tile without the hub running when the event was reopened, or when Director cleared its questions because nobody closed it.

!!! screenshot "director-wrapup-close"
    The Close of event tile, Not yet, with the Close the event button.

## What must be true before you close {#before-close}

Only one thing stops you: a protest that still waits for the room's ruling. The button in the window turns on once each protest is ruled.

Everything else in the list is a warning, and you can close anyway. Read these first, because some are hard to put right later:

- Matches that are not played.
- Results that wait for your decision. They count for nothing until you decide.
- Results kept aside, such as a second copy from another room. After you close, you can't count them anymore.
- Stages held back from the site.
- Stages that changed since they were published.
- Items that still wait in the outbox.
- Kiosk drives that are not cleared. The photos stay on them until you wipe them.
- A backup drive that is not attached, is behind, or can't be written.

## If nobody closes the event {#seven-days}

Close the event yourself when it is done. If nobody does, Director clears it in two steps. The event ends with its last day, or with its last match if that ends later.

1. Seven days after the event ends, Director clears its questions, on this computer and in the rooms. This happens with or without internet.
2. About seven days after the event ends, once an ACME server confirms the date, Director also deletes the phone numbers and emails of officials and contacts, and the photos nobody approved. This comes a day or more after the questions.

Results, names and approved photos stay. You can still correct results, publish, and close the event.

After the last match, the top of this screen says on which days this happens. Afterward it says what went, and when. Good to know:

- A computer that cannot reach a server waits 30 days before it deletes the phone numbers, emails and photos, counted from the first time Director finds the event due.
- If a file can't be rewritten, Director tries again the next time it looks.
- A backup drive that holds a newer copy of the event than this computer keeps its phone numbers and emails. [Backup and takeover](backup.md#drive-problem) names each such drive.
- If somebody is still changing the event, Director waits for a day with no change before it deletes them, but no more than seven days.
- An event you reopened gets seven days from the day you reopened it, or its own seven days if those end later. So an event you reopen long after it ended is cleared seven days after you reopen it.
- An event with no days is never cleared by itself. Set its days on [Event details](setup.md#details), or close it.
- If the last day is far ahead by mistake, nothing is cleared until a week after that day. Director says so when the day looks wrong. Correct it on [Event details](setup.md#details).
- If you changed an official's or contact's details on a computer without the season, those details stay until you open the event on the computer that has its season.

## Reopen the event {#reopen}

A closed event can be opened again to correct results. At the top of the screen, Director says when the event was closed, and that it is read only. Press **Reopen the event**. Director asks **Reopen the event?** and says what happens:

- The event can be edited again.
- The site keeps what is published now until you close the event again.
- Rooms that cleared their questions stay cleared. A room that does not hear that the event is open again clears them on the day that was set before.

**Keep it closed** changes nothing, and so does ++esc++. Press **Reopen the event** to go on. The screen then says when the event was reopened.

Correct the results, for example in the [Match record](match-record.md#correct), then close the event again. What changed is published then. Until you do:

- “Publish all results” is off.
- Live publishing and **Hold back** can still be set on [Publish](publish.md). They take effect at the next Close.
- A quizzer hidden by a coach is still taken off the site at once.

Things to know before you reopen:

- Reopening works without internet on this computer. The cloud copy catches up when the connection is back.
- A room that cleared its questions takes nothing more. To play there again, see [Rooms](rooms.md#closed).
- Question sets lost their questions at Close. Make them again before you send them; see [Question sets](sets.md#after-close).
- Director makes a new takeover key. A backup drive that is not plugged in keeps the old one until Director copies to it again; see [Backup and takeover](backup.md#ready).
- An event of an archived season can't be reopened.

!!! screenshot "director-wrapup-reopen"
    The Reopen the event question over a closed event.

## Tournament summary {#summary}

Under these tiles is the Tournament summary. See [Summary](summary.md). The button “Write the event article” opens the [Event article](article.md).

## Keys {#keys}

- ++ctrl+k++ finds any command by name, such as **Reopen the event**.
- ++tab++ moves between the buttons.

## See also {#see-also}

- [Publish](publish.md)
- [Summary](summary.md)
- [Events](events.md#close): what closing does.
- [Match record](match-record.md): correcting a result.
