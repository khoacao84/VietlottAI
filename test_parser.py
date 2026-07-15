from core.parser import parse_draws_page

html = """
<table>

<tr>
<td>02/06/2026</td>
<td>01353</td>
<td>
<span>01</span>
<span>03</span>
<span>05</span>
<span>16</span>
<span>37</span>
<span>51</span>
<span>42</span>
</td>
</tr>

<tr>
<td>30/05/2026</td>
<td>01352</td>
<td>
<span>02</span>
<span>08</span>
<span>20</span>
<span>24</span>
<span>25</span>
<span>42</span>
<span>44</span>
</td>
</tr>

</table>
"""

results = parse_draws_page(html)

for draw in results:
    print(draw)