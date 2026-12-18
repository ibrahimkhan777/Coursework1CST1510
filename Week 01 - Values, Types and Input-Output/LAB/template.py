"""
RECORD CHECK  -  IT lane
===========================

Run it:   python template.py
"""

# ==================================================================== INPUT
# 1. Ask the user for your three values.
#
#    - the first is TEXT      (a name, a hostname, an IP)  -> no conversion needed
#    - the second is a NUMBER (use float(), not int())
#    - the third  is a NUMBER (use float(), not int())
#
#    Remember: input() always gives back text.

hostname = input("Hostname : ")
gb_used = float(input("GB used : "))
gb_total = float(input("GB total : "))


# ================================================================== PROCESS
# 2. Work out what you were NOT given.       [Typical and above]
#
#    - difference : how far the first is from the second
#    - percent    : the first as a percentage of the second
#
#    Do not type the answers. Calculate them.

gb_free = gb_total - gb_used
percent_used = (gb_used / gb_total) * 100

# One percent of the total is useful for estimating how much disk space
# each percentage point represents.
gb_per_percent = gb_total / 100


# =================================================================== OUTPUT
# 3. Print the report.
#
#    Threshold : print the three values you were given, inside a border
#    Typical   : add difference and percent, 2 decimal places, right-aligned
#    Excellent : difference always shows its sign, plus one line of your own
#
#    Useful:   f"{value:>10.2f}"    right-aligned, 2 decimal places
#              f"{value:>+10.2f}"   the same, but always shows the sign

print()
print("=" * 34)
print(f"  RECORD CHECK  -  {hostname}")
print("=" * 34)

print(f"  Used        : {gb_used:>10.2f} GB")
print(f"  Total       : {gb_total:>10.2f} GB")
print(f"  Free        : {gb_free:>+10.2f} GB")
print(f"  Percent     : {percent_used:>10.2f} %")
print(f"  1% of total : {gb_per_percent:>10.2f} GB")

print("=" * 34)


# ==========================================================================
# 4. Before you finish:
#
#    [ ] Run it three times with different numbers
#    [ ] Run it with a total of 0 and write the error in your journal
#    [ ] Check every variable name says what it holds
#    [ ] Show it to the person next to you
