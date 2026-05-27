# EventSphere - Discover & Book Extraordinary Events

EventSphere is a production-optimized, high-performance web application designed for discovering, reserving, and managing concert tickets, tech workshops, comedy stages, and conferences. 

This repository contains a modern **Vue.js 3 Frontend** (optimized for Lighthouse, Web Vitals, and Accessibility) and a modular, transaction-safe **FastAPI Backend** (PostgreSQL/SQLAlchemy connection pooling, row-locking concurrency control, and secure JWT Authentication rotation).

---

## 1. Architecture Overview

EventSphere is structured as a decoupled client-server architecture:

```mermaid
graph TD
    subgraph Client [Vue.js 3 Frontend]
        UI[Views & Components] --> Pinia[Pinia State Stores]
        Pinia --> Fetch[API Client / HTTP]
        Router[Vue Router] --> UI
    end
    
    subgraph Server [FastAPI Backend]
        API[API Routers v1] --> Deps[Dependency Injection / Auth Guards]
        Deps --> CRUD[CRUD Data Access Layer]
        CRUD --> Models[SQLAlchemy DB Models]
        Models --> DB[(PostgreSQL / SQLite)]
    end
    
    Fetch <--> |JSON API Over HTTP| API
```

*   **Frontend**: Built on Vue 3 (Composition API), Vite, TailwindCSS, and GSAP. It is designed to minimize DOM size, eliminate layout shifts, and prefetch views recursively.
*   **Backend**: Powered by FastAPI, SQLAlchemy ORM, and PostgreSQL. It uses row-level database locks during checkout transactions and strictly segregates JWT access/refresh scopes.

---

## 2. Workspace Folder Structure

```text
eventsphere-workspace/
├── backend/                    # FastAPI Server Project
│   ├── app/
│   │   ├── main.py             # Server entrypoint and CORS setups
│   │   ├── core/               # Configurations, databases, safety and logs configs
│   │   │   ├── config.py       # Pydantic Settings environment parser
│   │   │   ├── database.py     # SQLAlchemy engine connection pools
│   │   │   ├── security.py     # JWT encode/decoders & bcrypt password hashing
│   │   │   └── logging.py      # Standard stdout logging formatter
│   │   ├── models/             # SQLAlchemy database tables mapping
│   │   │   ├── base.py         # Table registry aggregator
│   │   │   ├── user.py         # User credentials schema
│   │   │   ├── event.py        # Event properties schema
│   │   │   └── booking.py      # Transaction receipts schema
│   │   ├── schemas/            # Pydantic validation filters
│   │   │   ├── user.py         # User inputs and token response formats
│   │   │   ├── event.py        # Event create/update formats with camelCase fields
│   │   │   └── booking.py      # Constraints validators and service pricing
│   │   ├── crud/               # Database SQL query helpers
│   │   │   ├── user.py
│   │   │   ├── event.py
│   │   │   └── booking.py      # Row locking checkout transactions
│   │   ├── api/                # Versioned routers
│   │   │   ├── deps.py         # DB yielding and JWT scopes dependencies
│   │   │   └── v1/             # api/v1 routes
│   │   │       ├── api.py      # Router aggregation
│   │   │       ├── auth.py     # Login, refresh tokens, register
│   │   │       ├── events.py   # Events catalog
│   │   │       └── bookings.py # Ticket checkouts
│   │   └── errors/
│   │       └── handlers.py     # Validation filters & server crash interceptors
│   ├── .env                    # Local environment config
│   ├── requirements.txt        # Python package files
│   └── README.md               # Backend specific documentation
│
└── vue_frontend/               # Vue.js 3 Web Application
    ├── public/                 # Static asset folders
    ├── src/
    │   ├── App.vue             # Shell app with loading bars and feeds
    │   ├── main.ts             # App boostrapper
    │   ├── style.css           # Global Tailwind declarations
    │   ├── assets/             # Images and styles
    │   ├── components/         # Reusable global components
    │   │   ├── common/
    │   │   │   ├── OptimizedImage.vue # Blur-up, lazy, srcset handler
    │   │   │   ├── VirtualGrid.vue    # Window-scroll based list virtualizer
    │   │   │   ├── BaseButton.vue
    │   │   │   ├── BaseInput.vue
    │   │   │   └── BaseModal.vue      # Focus-trapped accessible dialog
    │   │   └── ui/             # Radix UI design systems primitive overlays
    │   ├── features/           # Feature-based pages and logic
    │   │   ├── events/         # Events listings and details view
    │   │   ├── auth/           # Login and accounts logic
    │   │   ├── booking/        # Receipts and modal registration logs
    │   │   ├── admin/          # Admin consoles dashboard
    │   │   └── errors/         # 404 views
    │   ├── router/             # Lazy-routed configurations & SEO hooks
    │   ├── stores/             # Pinia state stores (auth, events, ui)
    │   └── types/              # TS interface structures
    ├── vite.config.ts          # Bundler configurations
    ├── package.json            # Node dependency configurations
    └── task.md                 # Optimization task checklist
```

---

## 3. End-to-End API Flow

Every backend call traverses a secure, structured pathway:

```text
[Browser Client] 
     │
     ▼ (Sends HTTP JSON request with JWT headers)
[main.py app]
     │
     ▼ (Intercepts headers, decodes origin checks)
[deps.py OAuth2 / JWT Dependency]
     │
     ├─► Decodes Token signature using secret keys
     ├─► Enforces Type claim (Rejects "refresh" tokens on access endpoints)
     ├─► Retrieves DB user record and verifies active status
     │
     ▼ (Route Router)
[v1/bookings.py]
     │
     ▼ (CRUD Data Layer)
[crud/booking.py]
     │
     ├─► Calls SELECT ... FOR UPDATE to lock database event row
     ├─► Performs capacity validations
     ├─► Deducts tickets, updates database row, commits transactions
     │
     ▼ (JSON Serialization via Pydantic response models)
[Browser Client receives JSON response receipt]
```

---

## 4. State Management Flow

Client-side state is handled using **Pinia** and synchronized reactively:

```text
                               ┌─────────────┐
                    ┌─────────►│  ui Store   │◄─────────┐
                    │          └─────────────┘          │
                    │      (Triggers global toasts)     │
                    │                                   │
 ┌──────────────────┴─┐                         ┌───────┴────────────┐
 │    auth Store      │                         │    events Store    │
 ├────────────────────┤                         ├────────────────────┤
 │ - Token memory     │                         │ - Events array     │
 │ - User payload     │                         │ - Favorites list   │
 └─────────┬──────────┘                         └────────┬───────────┘
           │                                             │
           ▼ (Synchronizes Cache)                        ▼ (Synchronizes Cache)
┌───────────────────────┐                       ┌────────────────────┐
│     LocalStorage      │                       │   Local Cache      │
│ (Refreshes on reload) │                       │ (Syncs favorites)  │
└───────────────────────┘                       └────────────────────┘
```

*   **Auth Store**: Keeps authentication tokens in-memory. On initialization, it reads from `localStorage`. JWT token expirations are caught by HTTP client interceptors to automatically trigger the token refresh rotation pathway.
*   **Events Store**: Manages cached events. Operations like favoriting are written directly to local stores and saved in the user profile cache.
*   **UI Store**: Governs overlays, dark/light theme options, and standard toast feeds across the screen.

---

## 5. Performance Strategies

We built specific optimization strategies to maximize throughput and minimize load times:

### Frontend
1.  **Non-Blocking Fonts Preloading**: Moved Google Fonts `@import` imports out of style sheets into preconnected HTML `<link>` blocks inside the header. This allows concurrent downloads during parsing.
2.  **Optimized Image loading (LQIP & Srcset)**: We use [OptimizedImage.vue](file:///c:/Users/ratho/Desktop/test/vue_frontend/src/components/common/OptimizedImage.vue) to:
    *   Automatically generate `srcset` properties for Unsplash image paths to request the exact width resolution needed.
    *   Load small 20px blur previews (Low-Quality Image Placeholders) immediately, transitioning opacity to 100% when fully loaded.
    *   Provide explicit aspect-ratios and sizing parameters on tags to eliminate Cumulative Layout Shifts (CLS).
    *   Set `lazy` loading on cards and `eager` loading on hero images.
3.  **Window-Scroll Virtualization**: Added [VirtualGrid.vue](file:///c:/Users/ratho/Desktop/test/vue_frontend/src/components/common/VirtualGrid.vue) to limit mounted elements on listings to visible regions. It monitors column count changes dynamically (1, 2, or 3 columns) and positions visible cards without nested scroll bars.
4.  **Debounced Keyword Filters**: Intercepts search keyword changes on list pages with a 300ms delay, preventing unnecessary UI recalculations.
5.  **Chunk Prefetching**: Listens to card hovers (`mouseenter`) and focus triggers (`focusin`) to prefetch the `EventDetailView.vue` split code chunk before a user clicks.

### Backend
1.  **Database Connection Pooling**: SQLAlchemy is configured with `pool_pre_ping=True`, `pool_size=10`, and `max_overflow=20` to recycle database connection paths and eliminate overhead.
2.  **Database Row Locking**: Checks checkouts with database row-level locking via `.with_for_update()`. This queues concurrent ticket claims, preventing overbooking.
3.  **Token Rotation Strategy**: Access tokens are valid for 15 minutes, while refresh tokens last 30 days. Validating the token type claim prevents using a refresh token as an access token. Every `/refresh` call returns a new rotated refresh token to prevent reuse attacks.

---

## 6. Accessibility (a11y) Notes

EventSphere implements high accessibility standards targeting >90 Lighthouse ratings:

*   **Keyboard Navigation & Focus Trapping**: Uses Radix UI base modules in [BaseModal.vue](file:///c:/Users/ratho/Desktop/test/vue_frontend/src/components/common/BaseModal.vue) to capture focus loops inside popup drawers, restore focus to the trigger on close, and handle ESC key closures.
*   **Skip Links**: Provides a `"Skip to main content"` anchor helper on top of headers to let screen readers skip navigation headers.
*   **Aria Labels and Attributes**:
    *   Interactive elements (like the favorite heart button and mobile hamburger trigger) have descriptive attributes (`aria-pressed`, `aria-label`, `aria-expanded`, `aria-controls`).
    *   The route change progress indicator uses `role="progressbar"`, `aria-label="Loading page"`, and standard bounds (`valuemin="0"`, `valuemax="100"`).
*   **Input Associations**: Form inputs use custom validators that link `<label for="id">` and help error blocks (`aria-describedby="id-error"`, `aria-invalid="true"`).

---

## 7. SEO Optimizations

We built standard SEO practices to maximize index search compatibility:

*   **Semantic Layout Hierarchy**: Strict single `<h1>` headers per page, followed by sequential `<h2>` and `<h3>` tags for subcategories.
*   **Dynamic Title and Description Headers**: Implemented router metadata observers:
    ```typescript
    router.beforeEach((to, _from, next) => {
      document.title = to.meta.title ? `${to.meta.title} | EventSphere` : 'EventSphere'
      const desc = document.querySelector('meta[name="description"]')
      if (desc && to.meta.description) {
        desc.setAttribute('content', to.meta.description)
      }
      next()
    })
    ```
*   **Social Graphs (OG Tags)**: Defined base parameters in the HTML head mapping Open Graph properties (`og:type`, `og:title`, `og:image`, `og:description`) and Twitter Card summaries to provide clean link previews on social platforms.
