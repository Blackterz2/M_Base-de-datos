# Diagrama Entidad-Relación - Proyecto Gym

## Esquema de la Base de Datos `gym_bd`

```
┌─────────────────────┐       ┌─────────────────────┐
│  grupos_musculares │       │       ejercicios    │
├─────────────────────┤       ├─────────────────────┤
│ id (PK)             │◄──────│ id (PK)             │
│ nombre              │   1:N │ nombre              │
│ imagen              │       │ grupo_muscular_id(FK)
└─────────────────────┘       │ imagen              │
                              └─────────────────────┘
                                    ▲
                                    │ 1:N
                              ┌─────┴─────────────┐
                              │ rutina_ejercicios │
                              ├───────────────────┤
                              │ id (PK)           │
         ┌────────────────────│ rutina_id (FK)   │
         │ 1:N                 │ ejercicio_id (FK)│
┌────────▼────────┐           │ series_objetivo   │
│    rutinas      │           │ reps_objetivo     │
├─────────────────┤           └───────────────────┘
│ id (PK)         │
│ nombre          │                  ▲
│ descripcion     │                  │ N:1
└─────────────────┘                  │
                                     │
         ┌───────────────────────────┴───────────────┐
         │ 1:N                                         │ 1:N
┌────────▼────────┐                      ┌───────────▼────────┐
│    sesiones     │                      │   sesion_detalle    │
├─────────────────┤                      ├─────────────────────┤
│ id (PK)         │──────►sesion_id───►   │ id (PK)             │
│ nombre          │                      │ sesion_id (FK)      │
│ fecha           │                      │ ejercicio_id (FK)   │
│ estado          │                      │ series_numero       │
└─────────────────┘                      │ peso                │
                                           │ reps                │
                                           │ rir                 │
                                           │ tipo_serie          │
                                           └─────────────────────┘

┌─────────────┐
│   usuarios   │  (para futuro)
├─────────────┤
│ id (PK)     │
│ nombre      │
│ email       │
└─────────────┘
```

---

## Tablas Detalladas

### 1. grupos_musculares
```sql
CREATE TABLE grupos_musculares (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(50) NOT NULL,
    imagen VARCHAR(255) NULL
);
```

### 2. ejercicios
```sql
CREATE TABLE ejercicios (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    grupo_muscular_id INT NOT NULL,
    imagen VARCHAR(255) NULL,
    FOREIGN KEY (grupo_muscular_id) REFERENCES grupos_musculares(id)
);
```

### 3. rutinas
```sql
CREATE TABLE rutinas (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    descripcion TEXT NULL
);
```

### 4. rutina_ejercicios (PLANTILLA)
```sql
CREATE TABLE rutina_ejercicios (
    id INT AUTO_INCREMENT PRIMARY KEY,
    rutina_id INT NOT NULL,
    ejercicio_id INT NOT NULL,
    series_objetivo INT NOT NULL DEFAULT 3,
    reps_objetivo INT NOT NULL DEFAULT 10,
    FOREIGN KEY (rutina_id) REFERENCES rutinas(id),
    FOREIGN KEY (ejercicio_id) REFERENCES ejercicios(id)
);
```

### 5. sesiones (HISTORIAL)
```sql
CREATE TABLE sesiones (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    fecha DATETIME DEFAULT CURRENT_TIMESTAMP,
    estado ENUM('active', 'completed') DEFAULT 'active'
);
```

### 6. sesion_detalle (HISTORIAL REAL)
```sql
CREATE TABLE sesion_detalle (
    id INT AUTO_INCREMENT PRIMARY KEY,
    sesion_id INT NOT NULL,
    ejercicio_id INT NOT NULL,
    series_numero INT NOT NULL,
    peso DECIMAL(5,2) NOT NULL,
    reps INT NOT NULL,
    rir INT NULL,
    tipo_serie ENUM('N', 'W', 'F', 'D') DEFAULT 'N',
    FOREIGN KEY (sesion_id) REFERENCES sesiones(id),
    FOREIGN KEY (ejercicio_id) REFERENCES ejercicios(id)
);
```

### 7. usuarios (para futuro)
```sql
CREATE TABLE usuarios (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    email VARCHAR(100) NOT NULL UNIQUE
);
```

---

## Concepto Clave: Plantilla vs Historial

### Plantilla (rutina_ejercicios)
- Es la **"receta"** de la rutina
- Define cuántas series y reps objetivo
- **NO cambia** el pasado cuando la modificás
- Solo afecta **futuros** entrenamientos

### Historial (sesion_detalle)
- Es el **registro real** de cada entrenamiento
- Cada sesión es **inmutable** - no se modifica
- Permite ver la **evolución** del usuario
- Muestra **qué hizo realmente** ese día

### Ejemplo Práctico

|Fecha|Sesión|Registrado en|
|-----|------|-------------|
|Lunes 20/04|Push|sesion_detalle (historial)|
|Jueves 23/04|Push|sesion_detalle (historial)|
|Futuro|Push|sesion_detalle (nuevo registro)|

---

## Tipo de Serie

| Código|significado|Descripción|¿Cuenta para volumen?|
|-------|-----------|-----------|---------------------|
|N|Normal|Serie estándar|✅ Sí|
|W|Warmup|Calientamiento|❌ No|
|F|Failed|Fallaste la serie|✅ Sí|
|D|Drop|Serie descargada|✅ Sí|

---

## Datos Iniciales Sugeridos

### Grupos Musculares
- Pecho
- Espalda
- Piernas (Cuádriceps)
- Piernas (Femoral/Glúteos)
- Piernas (Gemelos)
- Hombros
- Bíceps
- Tríceps
- Core

### Rutinas Predefinidas
- Push (Empuje)
- Pull (Tracción)
- Legs (Piernas)