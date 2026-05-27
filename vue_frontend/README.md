# EventSphere Front-End Architecture Guide

Welcome to the documentation for **EventSphere** front-end. This document explains our core architectural decisions, routing lifecycle, global state management, and performance-optimized coding patterns.

---

## State Management: Pinia vs. Vuex

EventSphere utilizes **Pinia** as its central state manager. It offers several major benefits over the legacy Vuex engine:

1. **Elimination of Mutations**: In Vuex, state changes required committing mutations, introducing redundant boilerplates. Pinia eliminates mutations entirely—state is modified directly inside store actions, drastically simplifying code volume.
2. **First-Class TypeScript Support**: Pinia was built from the ground up for TypeScript. Types are automatically inferred from state properties, computed getters, and actions, without requiring complex wrapper types or interfaces.
3. **Zero Magic Strings**: Instead of committing string literals like `store.dispatch('auth/loginUser')`, Pinia operates via standard JavaScript method invocations (e.g., `authStore.login(email, pass)`), enabling full IDE autocompletion and compile-time diagnostics.
4. **Modular Architecture & Flat Structure**: Unlike Vuex's nested namespace tree, Pinia employs flat, independent stores. You can import and initialize only the stores a specific component depends on.
5. **Bundle Size**: Pinia has an extremely light footprint (~1.5KB), helping keep initial vendor bundle chunks small.

---

## Modular Store Design

To prevent a monolithic, unmaintainable state file, we split global variables into distinct domain stores under `src/stores/`:

```mermaid
graph TD
    App[Vue Components] -->|Uses| UIStore[ui.ts Store]
    App -->|Uses| AuthStore[auth.ts Store]
    App -->|Uses| EventStore[events.ts Store]
    
    UIStore -->|Manages| Theme[Theme Mode: Light/Dark]
    UIStore -->|Queue| Toasts[Feedback Toasts Queue]
    
    AuthStore -->|Manages| User[CurrentUser Session]
    AuthStore -->|Validates| Roles[User Authorization Roles]
    
    EventStore -->|Manages| Events[Events Catalog]
    EventStore -->|Manages| Bookings[Attendee Tickets Vault]
    EventStore -->|Syncs| LS[(Local Storage Cache)]
    
    EventStore -.->|Dispatches| Toasts
```

### 1. Authentication Store (`auth.ts`)
Manages user sessions, credentials, and access credentials. Persists authentication state (`currentUser`) to `localStorage` using a deep reactive watch hook.

### 2. Events & Ticketing Store (`events.ts`)
Manages event list state, ticket counts, ticket booking actions, and favorited states. Persisted to `localStorage` to serve as a local ticket wallet.

### 3. UI Control Store (`ui.ts`)
Manages global theme overrides (`light` vs `dark` layouts) and dispatches dynamic toast notification banners. Auto-dismisses toasts using timeout handlers to avoid memory leaks.

---

## Route Protection & Security Flow

We enforce page safety through metadata specifications and a central router navigation guard in `src/router/index.ts`:

```mermaid
sequenceDiagram
    autonumber
    actor User as Attendee / Guest
    participant Router as Vue Router Guard
    participant Auth as Auth Store
    participant Target as Destination Page

    User->>Router: Navigates to route (e.g. /admin)
    Note over Router: Intercept in beforeEach()
    Router->>Router: Check to.meta.requiresAuth
    alt Route is Protected
        Router->>Auth: Query isAuthenticated
        alt Unauthenticated
            Auth-->>Router: Guest session
            Router-->>User: Redirect to /login?redirect=/admin
        else Authenticated
            Auth-->>Router: User session (Role: attendee)
            Router->>Router: Match to.meta.roles
            alt Role unauthorized
                Router-->>User: Alert Denied & Redirect to /
            else Role authorized
                Router->>Target: Render Page View
            end
        end
    else Route is Public
        Router->>Target: Render Page View
    end
```

### Dynamic Redirect Parameters
When unauthenticated guests visit protected paths, the router intercepts the request and appends the requested path to the login URL (`/login?redirect=...`). Upon successful authentication, the login view automatically redirects the user back to their originally requested page.

---

## Performance Benefits

EventSphere is engineered to be highly performant and SEO-friendly:

- **Route Lazy-Loading**: Views are loaded dynamically via the webpack/vite dynamic import syntax (`() => import(...)`). The browser only downloads page bundle chunks when the route is requested, resulting in faster initial page loads.
- **Top Linear Progress indicator**: Since chunks are lazy loaded, we display a linear progress loader at the top of the viewport during route transitions, ensuring a responsive interface that keeps users informed.
- **Zero Cumulative Layout Shift (CLS)**: The `EventCard` component and image containers employ explicit aspect ratio parameters (`aspect-video`). This reserves the exact layout height before images load, preventing layout shifts (CLS Score: 0).
- **Native Image Lazy Loading**: Heavy cover images utilize native browser lazy-loading (`loading="lazy"`), delaying the asset request until it enters the viewport threshold.
- **State Serialization Watches**: Instead of using heavy, unconfigurable external storage state synchronization libraries, we use lightweight Vue `watch` blocks to selectively serialize only the state fields we want to persist.

---

## Scalability Considerations

- **Feature-Based Scaffolding**: Components, views, types, and composables are grouped by domain (e.g., `events`, `booking`, `auth` features). This modular organization prevents directory clutter as the app grows.
- **Path Aliases (`@/*`)**: Resolves imports relative to `/src`, preventing fragile relative pathing chains (e.g., `../../components`).
- **Decoupled Components (Presentation vs. Container)**: Presentation components (like `EventCard`) do not consume stores directly. They receive data through props and report mutations via emits. This pattern ensures components remain testable and reusable across different pages.
