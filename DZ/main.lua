local settings = require("settings")
local Stock = require("stock")

local command, code, value = arg[1], arg[2], arg[3]
local listing = command == "show" or command == "low"
if not (listing and #arg == 1 or command == "use" and #arg == 3) then
    io.stderr:write("Usage: <script> show | low | use <code> <amount>\n")
    os.exit(1)
end

local counts, load_error = Stock.load(settings)
if not counts then
    io.stderr:write("Could not load stock: ", load_error, "\n")
    os.exit(1)
end

if command == "use" then
    local amount = math.tointeger(tonumber(value))
    local remaining, use_error = Stock.use(settings.journal, counts, code, amount)
    if not remaining then
        io.stderr:write("Use rejected: ", use_error, "\n")
        os.exit(1)
    end
    print(("Used %d %s. Remaining: %d."):format(amount, code, remaining))
else
    print("Code | Material | Remaining | Minimum")
    for _, material in ipairs(settings.materials) do
        local count = counts[material.code]
        if command == "show" or count < material.minimum then
            print(("%s | %s | %d | %d"):format(
                material.code, material.name, count, material.minimum
            ))
        end
    end
end
