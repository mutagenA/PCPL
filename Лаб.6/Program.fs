module FSharpBase

open System
open System.Text

// 1. Кортежная и каррированная формы возвращают площадь и периметр.
let rectangleInfo (width, height) =
    (width * height, 2 * (width + height))

let rectangleInfoCurried width height =
    rectangleInfo (width, height)

// 2. Сумма целых чисел включительно с обычной рекурсией.
let rec sumRange (first: int) (last: int) =
    if first > last then
        0L
    elif first = last then
        int64 first
    else
        int64 first + sumRange (first + 1) last

// 3. Сумма с накопителем. Вызов loop завершает каждый шаг.
let sumRangeTail (first: int) (last: int) =
    let finish = int64 last

    let rec loop current total =
        if current > finish then
            total
        else
            loop (current + 1L) (total + current)

    loop (int64 first) 0L

// 4. Светофор. Каждая взаимно-рекурсивная функция соответствует состоянию.
type Signal =
    | Red
    | Green
    | Yellow

let trafficLight transitions =
    if transitions < 0 then
        invalidArg "transitions" "Число переходов должно быть неотрицательным."

    let rec red remaining trace =
        let nextTrace = Red :: trace
        if remaining = 0 then List.rev nextTrace
        else green (remaining - 1) nextTrace

    and green remaining trace =
        let nextTrace = Green :: trace
        if remaining = 0 then List.rev nextTrace
        else yellow (remaining - 1) nextTrace

    and yellow remaining trace =
        let nextTrace = Yellow :: trace
        if remaining = 0 then List.rev nextTrace
        else red (remaining - 1) nextTrace

    red transitions []

let private signalName = function
    | Red -> "красный"
    | Green -> "зелёный"
    | Yellow -> "жёлтый"

// 5. Три целых числа и лямбда в кортежной и каррированной формах.
let sumWithTuple (a, b, c, add: int * int * int -> int) =
    add (a, b, c)

let sumWithCurried a b c (add: int -> int -> int -> int) =
    add a b c

// 6. Во второй функции типы выводятся из операций над параметрами.
let makeTuple first second third =
    (first, second, third)

let makeTypedTuple first second third =
    makeTuple (first + 0) (second * 1.0) (third + "")

// 7. Сначала обобщаем операцию, затем фиксируем сложение для каждого типа.
let makeAdder add first second third =
    add (add first second) third

let addInts: int -> int -> int -> int = makeAdder (+)
let addFloats: float -> float -> float -> float = makeAdder (+)
let addStrings: string -> string -> string -> string = makeAdder (+)

let private isEven value = value % 2 = 0
let private square value = value * value

// 8. Список кортежей (число, квадрат, куб) для чётных элементов.
let evenPowers =
    [ for value in [1 .. 10] do
          if isEven value then
              let squared = square value
              yield (value, squared, squared * value) ]

// 9. Два обхода списка через Head и Tail.
let rec squaresIf (values: int list) =
    if List.isEmpty values then
        []
    else
        square values.Head :: squaresIf values.Tail

let rec squaresMatch = function
    | [] -> []
    | (_ :: _ as values) ->
        square values.Head :: squaresMatch values.Tail

// 10. Вложенные вызовы функций обработки списков.
let private prepareDirect values =
    List.sort (List.map square (List.filter isEven values))

let sumDirect values = List.sum (prepareDirect values)
let foldDirect values = List.fold (+) 0 (prepareDirect values)
let zipDirect labels values = List.zip labels (prepareDirect values)

// 11. Те же три комбинации с оператором потока.
let private preparePiped values =
    values
    |> List.filter isEven
    |> List.map square
    |> List.sort

let sumPiped values = values |> preparePiped |> List.sum
let foldPiped values = values |> preparePiped |> List.fold (+) 0
let zipPiped labels values = values |> preparePiped |> List.zip labels

// 12. Те же три комбинации с композицией.
let private prepareComposed =
    List.filter isEven >> List.map square >> List.sort

let sumComposed = prepareComposed >> List.sum
let foldComposed = prepareComposed >> List.fold (+) 0
let zipComposed labels = prepareComposed >> List.zip labels

let private printListResults heading sum folded pairs =
    printfn "%s" heading
    printfn "    List.sum = %d, List.fold = %d" sum folded
    printfn "    List.zip = %A" pairs

[<EntryPoint>]
let main _ =
    Console.OutputEncoding <- Encoding.UTF8
    printfn "Лабораторная работа № 4. Функции и обработка данных в F#"
    printfn ""

    printfn "1. Площадь и периметр прямоугольника 3 × 5 — %A и %A"
        (rectangleInfo (3, 5))
        (rectangleInfoCurried 3 5)

    printfn "2. Обычная рекурсия, сумма от 1 до 10 — %d" (sumRange 1 10)
    printfn "3. Хвостовая рекурсия, сумма от 1 до 10 — %d" (sumRangeTail 1 10)

    let trace = trafficLight 6 |> List.map signalName |> String.concat " -> "
    printfn "4. Светофор за 6 переходов — %s" trace

    let tupleSum = sumWithTuple (2, 3, 5, fun (a, b, c) -> a + b + c)
    let curriedSum = sumWithCurried 2 3 5 (fun a b c -> a + b + c)
    printfn "5. Сумма через лямбды — %d и %d" tupleSum curriedSum

    printfn "6. Обобщённый кортеж %A, кортеж с выведенными типами %A"
        (makeTuple true 42 "F#")
        (makeTypedTuple 42 2.5 "F#")

    printfn "7. Сложение int, float и string — %d, %g, %s"
        (addInts 1 2 3)
        (addFloats 1.5 2.5 3.0)
        (addStrings "Функции" " в " "F#")

    printfn "8. Чётные числа, их квадраты и кубы — %A" evenPowers

    let sample = [-2; 3; 4]
    printfn "9. Квадраты элементов %A — %A и %A"
        sample (squaresIf sample) (squaresMatch sample)

    let values = [8; 3; 2; 7; 6; 4]
    let labels = ["A"; "B"; "C"; "D"]
    printfn ""
    printfn "Список для пунктов 10–12 — %A" values

    printListResults "10. Вложенные вызовы"
        (sumDirect values) (foldDirect values) (zipDirect labels values)
    printListResults "11. Оператор потока |>"
        (sumPiped values) (foldPiped values) (zipPiped labels values)
    printListResults "12. Композиция >>"
        (sumComposed values) (foldComposed values) (zipComposed labels values)
    0