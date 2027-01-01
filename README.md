# Work by Tosco: the map

Live: https://farmeth.github.io/work/

The same data makes two sets of pages:

- `/work/` and `/work/<category>/` (this repo)
- one short address per group on the main site (repo `FarmETH/FarmETH.github.io`, cloned at `~/Movies/BuiltImpossible/FarmETH.github.io`):
  `/reels/ /ads/ /trailers/ /youtube/ /talking-head/ /ai-video/ /product-films/ /motion/ /animation/ /lessons/ /maps/ /saas/ /apps/ /3d/ /hardware/ /websites/ /shopify/ /brand/`

## Add a new sample (from the concepts repo)

1. Push the sample first, so https://farmeth.github.io/concepts/SLUG/ opens, with `film.mp4` and `film.jpg` in the folder.
2. Add ONE line to `SAMPLES` in `samples.py`. Its place in the list is its place on the pages (strongest first):

       ("SLUG","film","Short title","One true sentence. Vertical concept.","shorts ads hardware"),

   Use `"site"` instead of `"film"` for a website. The last text is 1 to 3 categories, the main one first.
   Say "concept" or "self-made sample". No client claims, no results, no contact details.
3. Get the newest version of both repos, then rebuild:

       git -C ~/Documents/Claude/work pull --ff-only
       git -C ~/Movies/BuiltImpossible/FarmETH.github.io pull --ff-only
       ~/Documents/Claude/work/rebuild.sh

   It prints `SKIPPED` for a sample that is not live yet. Run it again when it is.
4. Publish both repos (push again if it says "connection reset"):

       cd ~/Documents/Claude/work && git add -A && git commit -m "Add SLUG" && git push
       cd ~/Movies/BuiltImpossible/FarmETH.github.io && git add */index.html && git commit -m "Add SLUG to the group pages" && git push

If a film was rendered again: `./rebuild.sh SLUG` makes its picture and length new.

## Put a sample on the main page too (only the strongest, 8 to 12 in "New on the bench")

In the main page repo:

    S=~/Documents/Claude/pitch-samples/SLUG
    WH=800:450      # vertical film: WH=480:854
    ffmpeg -ss 0 -t 5 -i $S/film.mp4 -an -vf fps=24,scale=$WH -c:v libx264 -pix_fmt yuv420p -crf 29 -preset slow -movflags +faststart media/loop/SLUG.mp4
    ffmpeg -i $S/film.jpg -vf scale=$WH -q:v 4 media/poster/SLUG.jpg

Then in `index.html` add one `N('SLUG','Title',W,'0:12','One sentence. Concept for NAME.');` line (`V` for vertical)
next to the others, and put the slug in a `data-row` of `<section id="new">`. Commit the three files.

## Files

- `samples.py`: new samples, one line each. `items.py` + `tags.py`: all older pieces (a line in each), the categories, the short addresses (`ADDR`) and the joined groups (`UNION`).
- `thumbs.py`: thumbnails, video size and length. `build.py`: all pages. `motion3d.py`: `/work/motion-3d/`. `og.py`: share pictures. `rebuild.sh` runs the four.
- New category: add it to `CATS` in `tags.py` and its short name to `SHORT` in `build.py`. The short address is made by itself; add its link to `GROUPS` in the main page.
- Do not edit the built `index.html` files by hand.

All work shown is self-made: samples, concepts and practice work, unless a card says it is live on Tosco's own channel.
