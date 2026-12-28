# Event setup

Event setup holds one tab, **Reporter**, which lets people at the event send pictures from their phones. The rest of what you set up before the day has moved to the screens that use it. This page also covers Event details, where the event's name, days and rooms are kept.

## What you can do here {#what}

- Turn on Reporter, so people at the event can send you pictures.
- On Event details: name the event, say where and when it is held, and add its rooms.

## Where things moved {#moved}

- The event's name, venue, time zone, organization, days and rooms are on Event details: see [Event details](#details).
- The rounds and breaks of each day are on Schedule, on its tab **Days and rounds**: see [Days and rounds](schedule.md#days-rounds).
- The divisions, the rooms each division plays in, and the defaults a new stage starts from are on Stages: see [Stages and divisions](stages.md#divisions) and [Stage defaults](stages.md#defaults).
- Room groups are no longer made. Each division of a stage picks its own rooms on Stages. An event that was set up with room groups shows them on Stages, to read only.

## Reporter pictures {#reporter}

The tab **Reporter** lets people at the event send pictures from their phones. A picture waits on the Photos screen until you approve it, and nothing reaches a screen or the site before you do.

- If a picture shows a child in a sexual way, do not forward it or save it, not even to report it. Remove it, block the phone, and contact the authorities.
- When you close the event, Director deletes every Reporter picture you never approved, from the event folder and from the backup drives, and turns Reporter off. Approved pictures stay.
- Save all on the Photos screen saves a Reporter picture as Reporter-1.jpg, Reporter-2.jpg and so on. The file name never holds the sender's name or caption, and no Reporter picture is saved one at a time. Such a file is covered only by its sender's note, the one they agreed to on the Reporter page, so use it only as that note allows.
- The sender's first name and caption stay on this computer. They are never in the cloud copy, an export, feedback or a log.
- The hosting keeps a few days of request logs: the time, the network address of each phone, and the city and postal code worked out from it. ACME never joins them to a picture.
- A picture or name that is deleted in the cloud stays in the hosting's own backups for up to 7 days, then it is gone.
- If Director says the Reporter record on this computer is damaged, turn Reporter on again. It starts with a new code, and the old code ends on the event's last day.

Turning Reporter off, in any way, deletes the pictures that Director has not picked up from phones yet.

### When another computer runs the event {#reporter-moved}

On a computer that no longer runs the event, for example after another computer took over, the tab only says to use Reporter on the computer that runs it now. If Reporter may still be on for phones from this computer, the button **Turn Reporter off for phones** shows. It asks first, because it also turns Reporter off for the computer that runs the event: phones can send no more pictures until Reporter is turned on there, and pictures that Director has not picked up yet are deleted.

On the computer that runs the event, the tab says when Reporter was turned off for it. Turn Reporter on there to open it again. If the tab says that the page for this event has ended, first change the event's last day to today or later, then turn Reporter on.

If Reporter is still on for phones and it can't be turned off now, the tab says why, for example that there is no internet or that the person who turned it on has to sign in.

## Event details {#details}

Event details is not in the menu. To open it, go to Event Schedule and press **Details** on the event's row. **Back to Events** takes you back to the list.

!!! screenshot "director-setup-details"
    The Event details page with the Event tile, the Days, the Publishing tile, the Rooms tile and the Event folder tile.

The tile **Event** holds the **Event name**, the **Venue**, the **Time zone** and the **Organization**. Choose “None” for an event that belongs to no organization. When the event belongs to a season, the organization is the season's and changes only with the season. The tile also holds the **Fee**, in dollars, charged per team or per quizzer, and **Payment required**. Payment required only marks the event: collecting fees comes in a later update.

Under **Days** are the days of the event. Choose a date and press “Add day” to add one, or press “Remove” beside a day to take it out. The rounds and breaks of a day are set on Schedule: press **Go to Days and rounds** to open that tab.

The tile **Publishing** holds **Live publishing of finished matches**, with **Off** and **On**, the same setting as on [Publish](publish.md#live). Under **Site listing** is the community site's listing the event is linked to, or “Not linked to a listing”. The Teams screen links it.

### The save bar {#save}

Nothing you change in the tiles Event, Days and Rooms is kept until you press **Save**. While there are changes, the bar at the foot says “Unsaved changes”; press **Discard changes** to put everything back the way it was. When everything is kept, it says “All changes saved”. If you leave with changes, Director asks “Leave with unsaved changes?”. Press “Keep editing” to stay, or “Discard and leave” to drop them. Save is off while something cannot be saved, and the bar says why. Live publishing is kept at once.

When the event is closed, its season is archived, or another event's hub runs on this computer, the page can be read but not changed, and a line says why.

### Rooms {#rooms}

The tile **Rooms** lists each **Room** with the **Teams it seats**, its **Quizmaster**, and whether it has a **NextGEN device**. The column **In room groups** names its room groups in an event that was set up with them, and says “None” otherwise. Press **Add a room** to add one: give it a **Room name** and say how many teams it seats. Teams it seats is the most teams a match in the room can have, and stages fill rooms up to it. Check NextGEN device for a room that runs MatchMaker NextGEN. “Delete” removes a room. Director asks first, and says which room groups it leaves or that it holds no match.

The tile **Quizmasters** is a name only, for the head table: who runs which room. It is never in the room package, on Kiosk, on the site or in the cloud copy, and never in feedback or logs.

!!! screenshot "director-setup-rooms"
    The Rooms tile of Event details, with the Quizmasters tile.

The rooms a division plays in are picked on [Stages](stages.md#divisions).

### Event folder {#folder}

The tile **Event folder** shows the **Folder** the event was saved in when it was made. Director writes to it at once on every change. **Show in folder** opens the folder in Windows Explorer with the event's file picked out. If the folder is not where it was, the tile says **Folder not found** instead; if Windows cannot open it, Director says it could not show the folder, and you can press the button again.

## Keys {#keys}

- ++tab++ moves between the fields and the buttons, and ++enter++ presses a button.
- ++esc++ closes a box and changes nothing.
- ++ctrl+k++ finds any command by name.

## See also {#see-also}

- [Stages](stages.md)
- [Schedule](schedule.md)
- [Teams and quizzers](teams.md)
- [Photos](photos.md)
- [Getting started](getting-started.md)
