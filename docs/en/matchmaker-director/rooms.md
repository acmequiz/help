# Rooms

Rooms is the lower part of **Results**, in the **Current event** group of the menu. It is where you watch the rooms of the event while the day runs. It shows which rooms are connected, which match each one has open, whether it holds the latest schedule, and what has gone to it. You also send a room its package from here, and decide whether a room works only by drive.

Director's hub is what the rooms talk to. Rooms on Wi-Fi or Ethernet join it with the Event Code on their room sheets. A room on Sneaker Net does not join; the courier carries its package and its results on a drive.

## What you can do here {#what}

- Start the hub on the morning of the event.
- See every room in a row: how it is connected, its match, its schedule and its package.
- Send the package to all connected rooms, or send it again to one room.
- See which rooms still hold old questions, and send them the new ones.
- Allow a room to play a match it can't open yet.
- Allow or refuse a room that asks to move to another computer.
- Set a room to work only by drive, or turn Director's network off.
- Read what the courier's drives carried.

## Start the hub {#hub}

Until the hub runs, this part of Results says “The hub isn’t running”. Press “Start the hub” on the head-table computer on the morning of the event. Rooms on Wi-Fi or Ethernet need this computer on the same network. Each room gets the day’s package as it joins. A room on Sneaker Net gets its package on the courier’s first drive.

!!! screenshot "director-rooms-hub-off"
    The Rooms part of Results before the hub starts, with the Start the hub button.

If Director cannot start the hub, it says why under the button, and the same reason shows in a band at the top of the window.

### Kiosks and rooms find the hub {#find}

While the hub runs, a Kiosk on the same network finds it by itself and shows the event's name, so nobody has to type the hub's address. The room board then says “Kiosks and rooms can find this hub”. The finding stops when the hub stops or the event closes.

The first time you start the hub on a computer, Windows Firewall asks whether Director may use the network. Choose Allow, with Private networks checked. That one answer covers the rooms joining and the Kiosks finding the hub; no Kiosk or room computer is asked. If you choose Cancel, or Windows calls the event's network Public, other computers cannot reach the hub. Set the network to Private in Windows' network settings, or allow Director in Windows Security, under Firewall & network protection.

Type the hub's address on the Kiosk instead when:

- The room board says “Port in use: give them the address”. Another program on this computer holds the port Director answers on. The hub still runs, and Director tries the port again every few seconds.
- The Kiosk says it found nothing. Some networks, such as guest Wi-Fi, keep computers from seeing each other.

The hub's address is on the director's sheet and on the [Helpers](helpers.md) screen, like 192.168.1.20.

## The room board {#board}

Once the hub runs, the tile **Room board** lists the rooms of the event. Its heading line says whether the hub is on, and gives the hub check. The Event Code is in the top bar; read it to a room that is joining. The hub check is a short number each room can compare with its own screen to be sure it has found this hub and not another.

Each row is one room, with these columns: **Room**, **Works only by drive**, **Transport**, **Match**, **Schedule**, **Package**, **Last message** and **Last drive**.

- **Transport** says how the room is connected: Wi-Fi, Ethernet, QuizNet, Sneaker Net, or “Not connected”.
- **Match** says whether a match is open in the room, or in progress.
- **Schedule** says whether the room has the latest schedule, an older one, or none yet.
- **Package** says which package the room holds, and whether you need to send it again. See [Rooms with old questions](#old-questions).
- **Last message** and **Last drive** say how long ago the room was heard, and when the courier’s drive last carried something for it.

A room that has not sent a message for a minute is shown as not connected. A room on Sneaker Net is read from the courier’s drive. Press a room’s name to pick it. If the event has no rooms yet, it says “This event has no rooms yet. Add them on Event details.” See [Event details](setup.md#details).

!!! screenshot "director-rooms-board"
    The Room board with its rooms and the hub check, and the Event Code in the top bar above.

Press **Send the package to all connected rooms** to send every connected room what it should have now.

## A new Event Code {#new-code}

Make a new Event Code when someone is trying codes: the Event Code boxes in the top bar turn gold, and a band says that someone is trying Event Codes. While the hub runs and the event is not closed, the button **New Event Code** is next to the Rooms heading.

Press it. Director asks “Make a new Event Code?” and says that the old code stops working at once. Rooms, Kiosk screens, NextGEN computers and helpers that are connected now stay connected. One that connects again later, after a restart or a dropped network, needs the new code typed in. Press **Make a new Event Code** to go ahead, or **Cancel** to change nothing.

When it is done, a line says “New Event Code made.” The new code shows in the top bar. Give it to each room that connects from now on, and print the director's sheet again; see [Printing](printing.md#sheet).

## The picked room {#room}

The tile under the board is named for the room you picked. It repeats the room’s match, schedule, package, last message and last drive, and adds **Computer**, the computer that joined as this room and the key it uses.

These buttons are here:

- “Send the package again” sends the room its package. Later changes go out as revisions, not a new package, so send it again only to a room whose computer was replaced or whose question sets changed. The button shows for a connected room. For a room that is not connected, it shows only when the room has [old questions](#old-questions); otherwise the tile says that its package goes on the courier’s drive.
- “Release the room” and “Forget this computer” appear when a computer has joined as this room. Release stops Director taking that computer’s messages and drive files for the room. Forget also clears what Director knows about the computer, and the room’s computer joins again as a new one. Each asks you to confirm first.

When another computer joins as a room, for example after you allow a move or release the room, what waits for the room stays only if that computer can open it. Otherwise Director drops it, and the room’s line under **Package** says to send the package again.

!!! screenshot "director-rooms-room"
    The tile of a picked room with its details and its buttons.

### Rooms with old questions {#old-questions}

When you make a question set again, the rooms that already have their package still hold the old questions. Director does not send the new ones by itself. The room’s line under **Package** and in its tile then ends with “the question sets changed since its last package; send the package again” (or “send the package and the spares again”). While the hub runs, **Results** says it too, under “Needs you”; see [Needs you](home.md#needs-you). You see this only for a room that still has a match to play with one of those sets, and also when such a set was never sent to the room.

1. Send the package before the room’s next match. Pick the room and press “Send the package again”, or press “Send the package to” the room’s name under “Needs you”.
2. A room that is not connected has the button too. Its package goes when the room connects, or on the courier’s next drive.
3. The line then says that, until the new package gets there, the room plays the old questions. It also takes no new schedule until then.

The note goes away when Director hears that the room has the whole new package. For a room on Sneaker Net, that is when the courier’s drive comes back from the room.

### The package {#package}

The tile **The package** says what a room gets: its **Schedule**, **Rosters**, **Rules** and **Director’s time**. Rooms run on Director’s time, so it is the clock to set right. If a room has no matches yet, the tile says there is nothing to send.

## Allow a match {#allow}

A room opens a match by itself when its time comes. To play one out of order, or when the room's clock can't be trusted, the room asks you. The ask shows on **Results**, under “Needs you”, as the room and the match number with the button “Allow”. Press it, and the room opens the match once. When the room has no network, your Allow goes on the next drive. The “Allow log” lists every Allow. See [Results](home.md#day).

## Rooms that ask to move {#moves}

When a room is started on a different computer, it asks to move. While the hub runs, the request shows in **Needs you** on Results, with a number to compare. Read the number on the new computer’s screen; if the two match, press “Allow”, and if you do not know the computer, press “Refuse”. The old computer then stops being the room.

## Works only by drive, and Director’s network {#drive}

The switch **Director’s network** turns the network side of the hub on or off. While it is off, rooms on Wi-Fi or Ethernet cannot reach the hub, and the courier’s drive carries everything both ways. Director asks you to confirm each change and says which rooms it affects.

A room’s own switch, in the column **Works only by drive**, makes just that room use the courier’s drive. Its drive key ends when you turn it off. A room whose computer already has a key of its own cannot be set this way; its switch is gray and says why. When the network is turned back on, a blue note lists the rooms that still work only by drive.

!!! screenshot "director-rooms-drive"
    The Director's network switch and the Works only by drive switch of a room.

## Courier’s drives {#drives}

The tile **Courier’s drives** lists the rooms on Sneaker Net. Put a drive in at any time. Director reads it, writes what the rooms need, ejects it and says “Synchronization complete”. There is nothing to press, unless a room on the drive asks to play a match. Press “Show” beside a drive to see what it carried: “Read from the drive”, “Written to the drive” and “Checks”. Reading the same drive again changes nothing, and an older result never replaces a newer one.

### A room that asks by drive {#drive-ask}

When a drive brings a room's request to play a match, Director does not eject it. The message says **Leave the drive in**, and a line in Results stays until you decide.

- To allow it, press **Allow** beside the request in Results, under **Needs you**. Director writes your answer on the drive, and ejects it when no other request on it waits.
- To take the drive out without an answer, press **Eject the drive**. The request stays in Results, and a later **Allow** goes on the room's next drive.
- If Director can't write your answer on the drive, the drive stays in. Press **Try again**, or **Eject the drive**.

## After the event is closed {#closed}

When the event is closed, the board stays, with the hub off. A column “Clear-out” says, for each room, whether it has cleared out what Director sent it. The buttons that change a room are gone.

### Rooms that cleared their questions {#cleared}

At Close each room deletes its questions and Bible text, and its row reads “Cleared its questions at Close”. It takes nothing more, also when you [reopen the event](wrapup.md#reopen). To play there again, press “Leave this room” on the room's computer, join the event again and choose the room, and allow the move if Director asks. Then make its question sets again and send the package.

A room that was not closed also clears its questions by itself, seven days after its last match. Its line under **Package** reads “Cleared its questions seven days after its last match” first, and how many messages wait after that. To play there again, press “Leave this room” on the room's computer, join the event again and choose the room, and allow the move if Director asks. Then give its match a new time, make its question sets again and send the package.

## Keys {#keys}

- ++ctrl+k++ finds any command by name, such as sending the package or starting the hub.
- ++tab++ moves between the rows and buttons, and ++enter++ picks a room.
- ++esc++ closes a confirm or a window and changes nothing.

## See also {#see-also}

- [Results](home.md)
- [Schedule](schedule.md)
- [Event setup and Event details](setup.md)
- [Messages and help](messages.md)
- [Kiosk](kiosk.md)
