---
id: firefox-extensions-privacy
title: Few extensions, few leaks
part: system
order: 350
minutes: 13
needs: [firefox-search-tabs]
---

## idea
Firefox on this PC is set up by a rules file, not by clicking through its settings. The file is `/etc/firefox/policies/policies.json`. Firefox reads it at every start, and an update never replaces it.

```term policy
a rule for Firefox written by the PC's owner in a file; Firefox follows it and lists it at about:policies
```

```term extension
a small program added to a browser that can see and change the pages you open
```

The rules install two extensions and keep them installed: **uBlock Origin**, which stops ads and trackers before they load, and **Proton Pass**, which keeps your passwords. Firefox's own password store is switched off, so your passwords live in one place only. Both extensions update themselves.

Other rules: telemetry and studies are off; tracking protection is on, including cryptominers, fingerprinters and email trackers; pages load only over HTTPS; new tabs and the home page are blank; sponsored suggestions are off. Protected video (the kind streaming sites need) is allowed. Firefox's own updater is off: Firefox is updated with the rest of Void.

```term permission
what an extension may see or do; Firefox shows them on the extension's page in about:addons
```

The rules do not forbid other extensions, so the choice is yours. Each one asks for permissions. The widest reads "Access your data for all websites": that extension sees every page, your mail and your bank too. Few extensions means few programs that can see everything.

When a site breaks, uBlock Origin is the first suspect. Its panel, under the extensions button right of the address bar, has a large power button that turns blocking off for that one site.

## example
Read the rules Firefox is following right now.

```keys
Super+D, fire, Enter       Firefox opens
Ctrl+L                     the address is selected
about:policies, Enter      the Enterprise Policies page
```
```output
Active
Policy Name                 Policy Value
DisableAppUpdate            true
DisableTelemetry            true
ExtensionSettings           ...
HttpsOnlyMode               enabled
PasswordManagerEnabled      false
...
```

The page lists every rule from the file, with its value.

## exercise
Find out three things without guessing. First, which extensions are installed, and whether you can remove uBlock Origin. Second, what the shield at the left of the address bar says it blocked on a news site. Third, which permissions Proton Pass asks for.

```hint
about:addons lists the extensions. Click an extension's name to see its Permissions tab.
```

```answer
Ctrl+L, about:addons, Enter, then Extensions at the left: uBlock Origin and Proton Pass.
They have no Remove entry: the rules install them by force.
On a news site, click the shield left of the address bar: it lists the trackers Firefox stopped.
In about:addons, click Proton Pass, then its Permissions tab: the list of what it may see and do.
```

## quiz
```quiz
q: Which file holds the rules Firefox follows on this PC?
a: /etc/firefox/policies/policies.json
```

```quiz
q: Which address shows the rules in Firefox itself?
a: about:policies
```

```quiz
q: Why does Firefox never offer to save a password here?
a: The rules turn its password manager off; Proton Pass keeps passwords instead.
```

```quiz
q: A site breaks. What do you try first?
a: Turn uBlock Origin off for that site in its panel, reload with F5, and turn it back on if nothing changed.
```

## mistakes
- Adding many extensions "just to try": each one with access to all websites sees every page. Keep only what you use.
- Looking for Firefox's update button: it is off on purpose; `sudo xbps-install -Su` updates Firefox with everything else.
- Leaving uBlock Origin off for a site after testing: turn it back on unless the site truly needs it off.

## next
Next, Reader View and fullscreen for long, calm reading.
