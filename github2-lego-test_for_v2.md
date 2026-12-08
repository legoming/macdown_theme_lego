# GitHub2 Lego Typora v2.2.1 — regression test

Compare Technical / Reading in Light and Dark modes.

## 1. Responsive table width and wrapping

Expected: the table stays within the writing column, columns adapt to their contents and available width, and text wraps naturally. There must be no horizontal scrollbar. Check in both editor and HTML/PDF export.

| ID | Component | Long identifier / URL | Description | Status | Notes |
|---|---|---|---|---|---|
| 01 | Android Framework | `com.example.automotive.vehicle.property.VehiclePropertyService` | This is a long description that should wrap onto multiple lines inside its own cell without pushing the other columns or widening the table. | Confirmed | Normal text |
| 02 | AAOS | https://example.com/a/very/long/path/that/should/wrap/inside/the/table/cell/without/expanding/the/document/column | A long URL must break at safe points when required. | In review | Link wrapping |
| 03 | Google GAS | `com.google.android.apps.automotive.templates.host.long.package.identifier` | Inline code must wrap too; it must not preserve an unbroken line that stretches the table. | Pending | Code wrapping |
| 04 | UI | Short | Chinese text should wrap naturally at character boundaries while preserving readable spacing. | Done | 中文换行 |
| 05 | Storage | ROM / RAM | A final row confirms that short values remain compact while long descriptions receive the remaining width. | N/A | Mixed lengths |

## 2. TOC

[TOC]

## 3. Blockquote spacing

> This quote should have visible breathing room at both the top and bottom.
>
> Second line to check multi-line spacing.

## 4. Code block background

~~~java
public final class VehicleService {
    private static final String TAG = "VehicleService";

    public void start() {
        // One continuous code block, one soft background, no outline.
        System.out.println(TAG + " started");
    }
}
~~~

~~~kotlin
class Car(val model: String) {
    fun drive() = println("Driving $model")
}
~~~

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

~~~mermaid
flowchart TD
    A[Boot] --> B[Framework Ready]
    B --> C[Vehicle Service]
~~~

$$
E = mc^2
$$
