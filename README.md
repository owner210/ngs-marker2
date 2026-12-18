# Survey Marker Finder (BHunt)

Map to view NGS survey markers in Iowa. Works from the bundled file `data/marks.geojson` (no API calls).

## Features
- Map, search, nearby list, logged marks, badges
- 4 themes: Grey, Dark, Weird, and **Field Notes** (forest green / paper / safety orange)
- Google sign-in with cloud sync of your logs
- **Profiles**: display name, bio, avatar color and photo. They sync to your account, show up in search, and other signed-in users can view them
- Display names can only be changed once a minute (enforced by the server rules too)

## Updating the marker data
Open `converter.html` in a browser, pick your NGS `IA.zip`, download `marks.geojson`, and put it in `data/`.

## Firebase setup for profiles (one time)
1. Firebase console > Build > Firestore Database > **Rules**
2. Paste the contents of `firestore.rules` and click **Publish**
   (this replaces your current rules; the file keeps the existing `users/{uid}/private` rule)
3. Make sure Authentication > Settings > **Authorized domains** includes the domain the app is hosted on

Profile photos are resized to 128x128 JPEG (about 10 KB) and stored inside the profile document, so Firebase Storage
(and its paid plan) is not needed.

## Notes
- If you already have a cloud profile, it wins when you sign in on a new device.
- A profile is only published once you have picked a name other than "Surveyor".
