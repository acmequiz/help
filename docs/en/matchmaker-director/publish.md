# Publish

Publish is where you send the event's results to the website. Nothing reaches the site until you publish it, and each publish waits for internet, so you can press it with no connection and it goes when the computer finds one. It is in the **Current event** group of the menu.

What goes up is a stage's standings and its match scores, and the tournament summary once the event is closed. Hidden quizzers are never in what is sent.

## What you can do here {#what}

- Turn live publishing of finished matches on or off.
- Preview what the site will show for a stage, before you send it.
- Publish a stage, or publish it again after something changed.
- Hold a stage back so it stays off the site, and end the hold.
- Publish the tournament summary after you close the event.
- See which publishes have reached the site and which still wait.

## Live publishing {#live}

The first tile has the setting **Live publishing of finished matches**, with the two buttons **Off** and **On**. The line under it says what the setting does right now.

- **On**: each finished match publishes its stage again when the computer is online, and a correction publishes again without a click. Stages you held back stay off the site.
- **Off**: nothing goes to the site until you press **Publish**. Turning it on also publishes the stages that changed.

While live publishing is off, [Wrap-up](wrapup.md#publish-all) can publish all results at once.

!!! screenshot "director-publish-live"
    The Publish screen with the Live publishing of finished matches setting and its Off and On buttons.

## The stages {#stages}

The tile **Stages** has one row for each stage of the event, in the event's order, and a last row for the tournament summary. Its line says how many stages are published. Each row says where its copy stands, and has these buttons:

- **Preview** shows what the site will show for that row; see below.
- **Publish** sends the stage. It is off, with its reason beside it, until at least one match of the stage has finished. A stage you held back goes out when you press it, and the hold ends.
- “Publish again” takes the place of the button once the stage is published. It is off until a match, a score or a hide has changed since.
- **Hold back** keeps a stage off the site, even with live publishing on. For a held stage the button reads **Stop holding back**. A published stage has no Hold back button: nothing takes a copy off the site.

The mark on a row is one of “Published” with its time, “Changed since published”, “Not published”, “Held back”, “Waiting for internet” or “Not sent”. “Not sent” comes with the reason and what you can do: the site did not answer, or it refused the copy. Press “Publish again” to send a new copy.

!!! screenshot "director-publish-stages"
    The Stages tile with a published stage, a stage held back, and a stage that has not been published.

### The tournament summary {#summary}

The last row is **Tournament summary**. Its **Publish** button waits for you to close the event, and says “Waits for Close of event.” until then. When you close the event, the summary goes out with the Close, or on the next check. Read how the summary is made in [Summary](summary.md), and how to close the event in [Wrap-up](wrapup.md#close).

## Preview {#preview}

Press **Preview** on a row and the tile **What the site will show** opens under the stages. It shows the tables as the site will: for a stage, “Team standings” and “Match scores”; for the summary, “The event”, “Matches played” and “Stage winners”. A note says that hidden quizzers are left out, that a walk-in shows as “Walk-in quizzer”, and that there are no photos. The summary has nothing to preview until the event closes.

!!! screenshot "director-publish-preview"
    The preview of a stage, with its team standings and match scores.

## After a restore {#after-restore}

After an event is restored from the cloud copy, results can wait before they go to the community site. This happens when some records did not come back, or when results may have come in that were not published or did not reach the cloud before the restore. It also happens when a first publish would go out by itself, such as the summary of a closed event, or a played stage while live publishing is on. The screen says which it is. Read the list, or check the scores on [Standings](standings.md), and then press **Allow publishing**. While results wait, the article can't be published, but you can still withdraw it.

## When the computer is offline {#offline}

If the computer has no internet, a band at the top of the screen starts with “Offline.” and says that each publish waits in the outbox and goes when the computer finds internet. The button “Outbox” opens the [Outbox](outbox.md). Each row's mark says whether its copy has reached the site.

After the event is closed, only corrections can change results, unless you [reopen the event](wrapup.md#reopen). A correction marks its stage as changed, or publishes it again when live publishing is on.

## While the event is reopened {#reopened}

After you reopen an event, the screen says “Reopened.” The site keeps what is published now, and what you change goes out when you close the event again. A quizzer hidden by a coach is still taken off the site at once.

## See also {#see-also}

- [Outbox](outbox.md): what waits to go out, and syncing now.
- [Summary](summary.md): the tournament summary.
- [Standings](standings.md): the places a stage publishes.
- [Wrap-up](wrapup.md): publishing all results, closing and reopening the event.
