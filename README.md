# АУРУМ СТИЛЬ

Статическая витрина магазина с каталогом товаров, фильтрами по полу,
категории и размеру, поиском, корзиной и формой оформления заказа.

## Структура

```text
index.html
catalog.json
LICENSE
assets/
  logo.jpg
  women/
    jackets/
    coats/
    dresses/
    suits/
    tops/
    bottoms/
    shoes/
    accessories/
  men/
    jackets/
    coats/
    suits/
    shirts/
    bottoms/
    shoes/
    accessories/
```

Фотографии двух женских моделей находятся в `assets/women/jackets/`.
Логотип находится в `assets/logo.jpg`.

## Запуск локально

Откройте терминал в этой папке и запустите простой HTTP-сервер:

```bash
python3 -m http.server 8000
```

Затем откройте <http://localhost:8000>. HTTP-сервер нужен, чтобы браузер мог
загрузить `catalog.json`; сборка или Docker не требуются.

## Добавление товара

1. Поместите фотографию в папку пола и категории, например
   `assets/women/coats/coat-grey.jpg`.
2. Добавьте объект в массив `products` файла `catalog.json`:

```json
{
  "id": "AUR-W-03",
  "title": "Серое пальто",
  "gender": "women",
  "category": "coats",
  "categoryLabel": "Пальто",
  "price": 19900,
  "sizes": ["S", "M", "L"],
  "image": "assets/women/coats/coat-grey.jpg"
}
```

Допустимые `gender`: `women`, `men`. Категории должны соответствовать папкам
и значениям категорий в витрине. Цена задаётся числом в рублях. После изменения
JSON проверьте, что он корректно разбирается, а путь к фотографии существует.

## Лицензия

Проект не распространяется по MIT или иной открытой лицензии.
См. [LICENSE](LICENSE): все права защищены; материалы третьих лиц подчиняются
собственным условиям правообладателей.
