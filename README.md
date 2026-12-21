## Installation
```
pip install pytest-playwright
playwright install
```

### Playwright
1. Built-in Auto-waiting
2. Isolated Browser Context
3. Web First Assertions
4. User facing locators

#### Locators
```commandline
get_by_role() - Button, links, headings, checkboxes, textboxes
get_by_label - Form fields tied <label> aria-label
get_by_placeholder - Input with placeholder text
get_by_text - Visible text on the screen
get_by_test_id - 
```

### Browser
3 layers
1. Browser: Single browser instance (chromium, firefox) - launched per test session
2. BrowserContext: isolated, incognito-type session
3. Page: A single tab inside the BrowserContext