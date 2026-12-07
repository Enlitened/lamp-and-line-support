"""The "More apps by Colin Sergay" block every page's footer carries.

One line per other app, each linking that app's own website, in static HTML so
search engines read it. build_bible.py and build_locales.py write it into their
pages; the hand-written pages carry the same block between the
<!-- more-apps --> markers, so a change here is made there too (stdlib Python 3.9).
"""

MORE_APPS = """<!-- more-apps -->
<nav class="more-apps" aria-label="More apps by Colin Sergay">
  <h2>More apps by Colin Sergay</h2>
  <ul>
    <li><a href="https://japa.life/">Japa</a>: a mala, rosary and tasbih counter for iPhone, iPad and Apple Watch</li>
    <li><a href="https://vialog.club/">Vialog</a>: a private injection tracker for your schedule, records and reminders</li>
    <li><a href="https://enlitened.github.io/arrival-sky/">Arrival Sky</a>: the stars, the Moon and the planets as they are right now from where you stand</li>
    <li><a href="https://sipworthy.app/">Sipworthy</a>: a private coffee journal to rate café coffees and dial in your beans at home</li>
    <li><a href="https://enlitened.github.io/truerate-support/">TrueRate</a>: take-home pay after tax, GST and super for Australian contractors</li>
    <li><a href="https://enlitened.github.io/nimbus-support/">Dawn</a>: Australian weather explained for your day, on iPhone and Apple Watch</li>
    <li><a href="https://enlitened.github.io/tally-support/">Tally</a>: sales, downloads, analytics and reviews for your App Store apps at a glance</li>
    <li><a href="https://enlitened.github.io/dusk-support/">Dusk</a>: dark mode for every website in Safari, in colors that look designed, not inverted</li>
    <li><a href="https://elfclean.app/">ElfClean</a>: a Mac cleaner that finds the space AI tools, models, old node_modules and Xcode leave behind</li>
    <li><a href="https://enlitened.github.io/drawingstories-support/">Drawing Stories</a>: a bedtime story starring the character in your child's drawing</li>
    <li><a href="https://enlitened.github.io/little-cue-support/">Little Cues</a>: a baby feed, sleep and diaper log for iPhone and Apple Watch</li>
    <li><a href="https://enlitened.github.io/dose-support/">Medibee</a>: a pill reminder that shows what to take today and keeps a record of what you took</li>
  </ul>
</nav>
<!-- /more-apps -->"""


def more_apps(indent="    ", lang=None):
    """The block, each line indented; lang="en" marks it English on a translated page."""
    text = MORE_APPS
    if lang:
        text = text.replace('<nav class="more-apps"', '<nav class="more-apps" lang="%s"' % lang, 1)
    return "\n".join(indent + line for line in text.split("\n"))
