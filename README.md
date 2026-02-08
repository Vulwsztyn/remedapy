# Remedapy

![pipeline status](https://ci.codeberg.org/api/badges/16271/status.svg
)

## Misc

- [ ] docs
- [ ] ci
- [ ] int vs float tests for math
- [ ] make map get iterable and return iterable
- [ ] gt gte lt lte

## Functions

### Array

- [x] allPass
- [x] anyPass
- [x] chunk
- [x] concat
- [x] countBy
- [x] difference
- [x] differenceWith
- [x] drop
- [x] dropFirstBy
- [x] dropLast
- [x] dropLastWhile
- [x] dropWhile
- [x] filter
- [x] find
- [x] findIndex
- [x] findLast
- [x] findLastIndex
- [x] first
- [x] firstBy
- [x] flat
- [x] flatMap
- [x] forEach
- [x] groupBy
- [x] groupByProp
- [x] hasAtLeast - not doing this
- [x] indexBy
- [x] intersection
- [x] intersectionWith
- [x] join
- [x] last
- [x] length
- [x] map
- [x] mapToObj
- [x] mapWithFeedback
- [x] meanBy
- [x] mergeAll
- [x] nthBy
- [x] only
- [x] partition
- [x] range
- [x] rankBy
- [x] reduce
- [x] reverse
- [x] sample
- [x] shuffle
- [x] sort - replaced by what sort_by is doing in js
- [x] sortBy
- [x] sortedIndex
- [x] sortedIndexBy
- [x] sortedIndexWith
- [x] sortedLastIndex
- [x] sortedLastIndexBy
- [x] splice
- [x] splitAt
- [x] splitWhen
- [x] sumBy
- [x] swapIndices
- [x] take
- [x] takeFirstBy
- [x] takeLast
- [x] takeLastWhile
- [x] takeWhile
- [x] times
- [x] unique
- [x] uniqueBy
- [x] uniqueWith
- [x] zip
- [x] zipWith

### Function

- [x] conditional
- [x] constant
- [x] debounce - deprecated
- [x] doNothing
- [x] funnel - frontend related so no sense
- [x] identity
- [x] once
- [x] partialBind
- [x] partialLastBind - no way to type this
- [x] pipe
- [x] piped
- [ ] purry
- [x] when

### Guard

- [ ] hasSubObject
- [x] isArray
- [ ] isBigInt
- [x] isBoolean
- [ ] isDate
- [ ] isDeepEqual
- [ ] isDefined
- [x] isEmpty
- [ ] isEmptyish
- [ ] isError
- [x] isFunction - is_callable
- [ ] isIncludedIn
- [ ] isNonNull
- [x] isNonNullish
- [ ] isNot
- [ ] isNullish
- [x] isNumber
- [ ] isObjectType
- [ ] isPlainObject
- [ ] isPromise
- [ ] isShallowEqual
- [ ] isStrictEqual
- [x] isString
- [x] isSymbol - no sense
- [x] isTruthy

### Number

- [x] add
- [x] ceil
- [x] clamp
- [ ] divide
- [x] floor
- [x] mean
- [ ] median
- [x] multiply
- [ ] product
- [ ] randomBigInt
- [ ] randomInteger
- [x] round
- [x] subtract
- [x] sum

### Object

- [ ] addProp
- [ ] clone
- [x] entries
- [x] evolve
- [x] forEachObj
- [x] fromEntries
- [x] fromKeys
- [x] invert
- [x] keys
- [x] mapKeys
- [x] mapValues
- [x] merge
- [x] mergeDeep
- [ ] objOf
- [x] omit
- [x] omitBy
- [x] pathOr
- [x] pick
- [x] pickBy
- [x] prop
- [x] pullObject
- [x] set
- [x] setPath
- [x] swapProps
- [x] values

### Other

- [x] defaultTo
- [x] tap

### String

- [x] capitalize
- [x] endsWith
- [x] randomString
- [x] sliceString
- [x] split
- [x] startsWith
- [x] toCamelCase
- [x] toKebabCase
- [x] toLowerCase
- [x] toSnakeCase
- [x] toTitleCase
- [x] toUpperCase
- [x] truncate
- [x] uncapitalize
