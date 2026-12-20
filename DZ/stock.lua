local Stock = {}
function Stock.load(settings)
    local counts = {}
    for _, material in ipairs(settings.materials) do
        counts[material.code] = material.initial
    end
    local journal, open_error = io.open(settings.journal, "rb")
    if not journal then
        return nil, open_error
    end

    local text, read_error = journal:read("*a")
    local closed, close_error = journal:close()
    if not text or not closed then
        return nil, read_error or close_error
    end
    local position = 1
    for line, next_position in text:gmatch("([^\n]*)\n()") do
        local code, digits = line:match("^(%a+)\t(%d+)\r?$")
        local amount = math.tointeger(tonumber(digits))
        local count = counts[code]
        if not count or not amount or amount < 1 or amount > count then
            return nil, ("Invalid journal entry at byte %d."):format(position)
        end
        counts[code] = count - amount
        position = next_position
    end
    if position <= #text then
        return nil, "The journal ends with an incomplete entry."
    end
    return counts
end
function Stock.use(journal_path, counts, code, amount)
    local count = counts[code]
    if count == nil then
        return nil, "Unknown material code."
    end
    if not amount or amount < 1 then
        return nil, "Amount must be a positive whole number."
    end
    if amount > count then
        return nil, "Insufficient stock."
    end

    local journal, open_error = io.open(journal_path, "ab")
    if not journal then
        return nil, open_error
    end
    local written, write_error = journal:write(("%s\t%d\n"):format(code, amount))
    local closed, close_error = journal:close()
    if not written or not closed then
        return nil, write_error or close_error
    end
    return count - amount
end
return Stock