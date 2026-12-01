"""Sample RSS/Atom documents used across tests."""

RSS = b"""<?xml version="1.0"?>
<rss version="2.0"><channel><title>Example</title>
  <item>
    <title>Newest &amp; best story</title>
    <link>https://example.test/a?utm_source=rss&amp;id=1</link>
    <description><![CDATA[<p>Hello <b>world</b>.</p>]]></description>
    <pubDate>Tue, 01 Dec 2026 10:00:00 GMT</pubDate>
  </item>
  <item>
    <title>Older story</title>
    <link>https://example.test/b</link>
    <pubDate>Mon, 30 Nov 2026 08:00:00 GMT</pubDate>
  </item>
  <item>
    <title>No link here</title>
  </item>
  <item>
    <title>Future-dated story</title>
    <link>https://example.test/future</link>
    <pubDate>Fri, 01 Jan 2027 00:00:00 GMT</pubDate>
  </item>
</channel></rss>
"""

ATOM = b"""<?xml version="1.0" encoding="utf-8"?>
<feed xmlns="http://www.w3.org/2005/Atom"><title>Atom Example</title>
  <entry>
    <title>Newest &amp; best story</title>
    <link href="https://www.example.test/a/?id=1&amp;fbclid=xyz"/>
    <updated>2026-12-01T09:00:00Z</updated>
    <summary>Duplicate of the RSS one via a different URL.</summary>
  </entry>
  <entry>
    <title>Atom only</title>
    <link href="https://atom.test/c"/>
    <updated>2026-12-01T11:00:00Z</updated>
  </entry>
</feed>
"""
