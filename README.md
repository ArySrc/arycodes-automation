# ArySrc demo discovery

Run `python pages.py` with Python 3 and an authenticated GitHub CLI. Review candidates, then use `python pages.py --apply`. The script reads every page of public ArySrc repositories and never updates an existing Pages configuration. A failed request exits nonzero after processing the remaining candidates.

## Publish a static demo

Review the entire default branch for public hosting, including credentials and assets. Add index.html and an empty .nojekyll at the root, use relative links and add the arycodes-demo topic last. The default branch root becomes public. GitHub Pages builds subsequent pushes. Removing the topic does not disable a site. Projects with package.json or CNAME need manual configuration. Configure Vite or React builds in the project repository with its own Pages workflow and repository base path.

Use arycodes-project for projects, arycodes-tool for utilities, arycodes-template for templates and arycodes-component for components. Reserve arycodes-featured for homepage picks. Only arycodes-demo opts into hosting.

## Scheduled runs

Protect main and restrict workflow changes to trusted maintainers. Set the Actions secret PAGES_TOKEN to a fine-grained ArySrc token limited to approved demo repositories with Contents read, Pages write and Administration write. [GitHub documents the required write permissions](https://docs.github.com/en/rest/pages/pages#create-a-github-pages-site). Include new repositories in its grant before opting them in. Never paste a token into a workflow or commit it.

Run Discover ArySrc demos manually on main with apply unchecked. Review the log. Set the Actions variable AUTO_ENABLE to true to enable daily application at 04:27 UTC. Unset the variable to pause. Rotate the secret before expiry.
