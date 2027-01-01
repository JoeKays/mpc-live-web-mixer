-- The script runs inside the MPC, which provides its API as globals. Everything else that is global is a bug.
std = "max"
unused_args = false
max_line_length = 200
ignore = { "212", "421", "431" }        -- shadowing is on purpose, as `local q` for a handle
files["WebMixer.lua"] = { globals = { "mpc", "print" } }
