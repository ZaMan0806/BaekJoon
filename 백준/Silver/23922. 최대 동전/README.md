# [Silver V] 최대 동전 - 23922 

[문제 링크](https://acmicpc.net/problem/23922) 

### 성능 요약

메모리: 191168 KB, 시간: 1188 ms, 언어: PyPy3, 점수: 15점

### 분류

브루트포싱

### 제출 일자

2026년 12월 24일 08:30:10

### 문제 설명

<p>Mike has a square matrix with&nbsp;<b>N</b>&nbsp;rows and&nbsp;<b>N</b>&nbsp;columns. Cell (i,j) denotes the cell present at row i and column j. Cell (1,1) denotes the top left corner of the matrix. Each cell has some amount of coins associated with it and Mike can collect them only if he visits that cell.&nbsp;<b>C<sub>i,j</sub></b>&nbsp;represents the number of coins in cell with row i and column j. From a cell (i,j), Mike can decide to go to cell (i+1,j+1) or cell (i-1,j-1), as long as the cell lies within the boundaries of the matrix and has not been visited yet. He can choose to start the journey from any cell and choose to stop at any point. Mike wants to maximize the number of coins he can collect. Please help him determine the maximum number of coins he can collect.</p>

### 입력 

 <p>The first line of the input gives the number of test cases,&nbsp;<b>T</b>.&nbsp;<b>T</b>&nbsp;test cases follow. Each test case begins with a line containing the integer&nbsp;<b>N</b>. The next&nbsp;<b>N</b>&nbsp;lines contain&nbsp;<b>N</b>&nbsp;integers each. The j-th integer in the i-th line represents the number of coins&nbsp;<b>C<sub>i,j</sub></b>&nbsp;in cell (i,j).</p>

### 출력 

 <p>For each test case, output one line containing&nbsp;<code>Case #x: y</code>, where&nbsp;<code>x</code>&nbsp;is the test case number (starting from 1) and&nbsp;<code>y</code>&nbsp;is the maximum number of coins Mike can collect.</p>

### Test Set 1 (7점)

<ul>
<li>1 ≤&nbsp;<b>N</b>&nbsp;≤ 100.</li>
</ul>

### Test Set 2 (8점)

<ul>
<li>1 ≤&nbsp;<b>N</b>&nbsp;≤ 10<sup>3</sup>&nbsp;in at most 10 cases.</li>
<li>1 ≤&nbsp;<b>N</b>&nbsp;≤ 100 in all other cases.</li>
</ul>

