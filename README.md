you should list every video file you want the player to use in the videos array.

Think of the manifest as the map for your format:

If it’s not listed, your JS loader won’t know it exists.

The src field must match the exact path inside the .gvf bundle (e.g., media/front.mp4).

Example with full set (0, 90, 180, 270):
{
  "version": "1.0",
  "name": "Sample Set",
  "default_angle": 0,
  "videos": [
    {
      "angle": 0,
      "src": "media/front.mp4",
      "mime": "video/mp4",
      "label": "Front"
    },
    {
      "angle": 90,
      "src": "media/right.mp4",
      "mime": "video/mp4",
      "label": "Right"
    },
    {
      "angle": 180,
      "src": "media/back.mp4",
      "mime": "video/mp4",
      "label": "Back"
    },
    {
      "angle": 270,
      "src": "media/left.mp4",
      "mime": "video/mp4",
      "label": "Left"
    }
  ],
  "snap": 45,
  "loop": true,
  "autoplay": true
}