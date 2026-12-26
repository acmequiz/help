# Outbox

The outbox is what Director keeps for the internet. The event runs on the hub's own network, so only a few things have to reach the cloud or the website: a walk-in quizzer, a publish, a flagged question, feedback, and the event's copy in the cloud. When the computer has no internet they wait here, and they go by themselves, in order, when it finds one. The Outbox screen shows what waits and why. It is in the **Current event** group of the menu.

Nothing the outbox holds stops a match, a result or a check-in.

## What you can do here {#what}

- See whether this computer is online and how many items wait.
- Read, for each kind of item, how many wait and what its status is.
- Send what waits right away, when the computer is online.

## What waits {#list}

The tile is named for the event. Its first line says whether the computer is online or offline, and how many items wait, or that nothing waits. The table lists the kinds in the order they go, each with a line about what it holds:

- **Walk-in quizzers to merge**: walk-ins you added, so their coach can claim them and the site can name them.
- **Publishes**: each stage's standings and match scores for the site; see [Publish](publish.md).
- **Question flags**: questions flagged for the question editor.
- **Feedback**: reports from Feedback and crash reports.
- **Cloud copy changes**: results, check-in, revisions and corrections for the event's copy in the cloud.

The columns are **What, in the order it goes**, **Items** and **Status**. The status of a kind is one of these:

- “Nothing waiting”.
- “Waits for internet”, while the computer is offline.
- “Tries again at” a time, when the site did not answer and Director will try again by itself.
- “Waits its turn”, when an earlier kind has to go first.
- “Needs internet”.
- “Kept on this computer until it can go”, or “Kept on this computer: a later update of Director sends it”, for items that stay here until then.

When the computer is offline, a band says “No internet here.” and that everything goes on its own when the computer finds internet.

!!! screenshot "director-outbox-list"
    The Outbox screen with the event's tile and the table of what waits.

## Results only on this computer {#results-home}

A room with a newer version of NextGEN can send a result that your version of Director can't put in the cloud copy. The result stays on this computer, and a line under the table names its match, for example: “Only on this computer, not in the cloud: the result of match 2. Update Director to send it up.”

Update Director. The line then goes away, and the result goes up with the other cloud copy changes.

## Sync now {#sync}

The button **Sync now** sends what waits right away. It is off while the computer has no internet, and the screen says that everything goes on its own then. When it is on, the line beside it says what it does: it sends what waits right away, or, for the cloud copy, tries the copy now.

Some things never go through the outbox: the Event Code, the event key and the quizmaster names are never sent. A busy answer from the cloud is tried again quietly.

!!! screenshot "director-outbox-sync"
    The Sync now button and the note about what never goes.

## See also {#see-also}

- [Publish](publish.md): what goes to the website.
- [Results](home.md): the day, and what waits to go to the rooms.
- [Events](events.md): your events in the cloud.
