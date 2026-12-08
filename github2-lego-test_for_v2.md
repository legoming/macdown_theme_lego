# GitHub2 Lego Typora v2.2 — regression test

Compare Technical / Reading in Light and Dark modes.

## 1. Table width

The table must remain within the text column. Long URLs and code identifiers must wrap.

| Short | Medium width header | Very long column heading intended to stress available width | Value |
|---|---|---|---|
| A | Android Framework | https://example.com/a/very/long/path/that/should/wrap/inside/the/table/cell/without/expanding/the/document/column | 123 |
| B | AAOS | `com.example.automotive.very.long.package.name.without.spaces` | 456 |
| C | Long text inside a cell should wrap without widening the document column. | Text | 789 |

## 2. TOC

[TOC]

## 3. Blockquote spacing

> This quote should have visible breathing room at both the top and bottom.
>
> Second line to check multi-line spacing.

## 4. Code block background

```java
public final class VehicleService {
    private static final String TAG = "VehicleService";

    public void start() {
        // One continuous code block, one soft background, no outline.
        System.out.println(TAG + " started");
    }
}
```

```kotlin
class Car(val model: String) {
    fun drive() = println("Driving $model")
}
```

## 5. Inline code and alerts

Inline code: `android.hardware.automotive`, `ActivityManagerService`.

> [!NOTE]
> Note alert for both light and dark palettes.

> [!WARNING]
> Warning alert should remain readable in dark mode.

> [!TIP]
> Tip alert should use a restrained accent.

## 6. Legacy HTML blocks

<note>Note block with readable foreground and background.</note>
<warning>Warning block with readable foreground and background.</warning>
<success>Success block with readable foreground and background.</success>

## 7. Mermaid and math

```mermaid
flowchart TD
    A[Boot] --> B[Framework Ready]
    B --> C[Vehicle Service]
```

$$
E = mc^2
$$
