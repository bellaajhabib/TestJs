from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
from pathlib import Path
from textwrap import dedent
from io import BytesIO
from zipfile import ZipFile
from reportlab.lib.utils import ImageReader
import os
docs=Path(__file__).resolve().parents[1]
project=docs.parents[1]
fonts=Path(os.environ.get("TESTJS_FONTS", "/mnt/c/Windows/Fonts" if Path('/mnt/c/Windows/Fonts').exists() else "C:/Windows/Fonts"))
def cover():
    with ZipFile(docs/'react-unit-testing.pptx') as deck:
        return ImageReader(BytesIO(deck.read('ppt/media/image1.png')))
for k,f in zip(['A','B','G','GB','M','MB'],['arial','arialbd','georgia','georgiab','consola','consolab']):
    fm.registerFont(TTFont(k,str(fonts/(f+'.ttf'))))
C=canvas.Canvas(str(docs/'react-unit-testing.pdf'),pagesize=(612,828),pageCompression=1)
C.setTitle('React unit testing with Vitest | TestJS course | 0.1')
C.setAuthor('TestJS learning series')
ink='#0B3036'; body='#203E45'; muted='#4B6469'; teal='#006E66'; sea='#A7F1DC'; rust='#AF4025'; cream='#FAF9F4'; pale='#E6F3EE'; coral='#FF916E'
def rect(x,y,w,h,col):
    C.setFillColor(HexColor(col));C.rect(x,828-y-h,w,h,fill=1,stroke=0)
def txt(x,y,s,font='A',sz=11,col=ink,align='l'):
    C.setFillColor(HexColor(col));C.setFont(font,sz)
    {'l':C.drawString,'r':C.drawRightString,'c':C.drawCentredString}[align](x,828-y,s)
def link(n,x,y,w,h):
    C.linkRect('',f'page{n}',(x,828-y-h,x+w,828-y),relative=0,thickness=0)
def wrap(s,w,ft,sz):
    out=[]
    for part in s.split('\n'):
        line=''
        for word in part.split():
            test=(line+' '+word).strip()
            if fm.stringWidth(test,ft,sz)>w and line:
                out.append(line);line=word
            else:line=test
        out.append(line)
    return out
def block(s,x,y,w,ft='A',sz=11.6,ld=17,col=body):
    for line in wrap(s,w,ft,sz):
        txt(x,y,line,ft,sz,col);y+=ld
    return y
n=1
rect(0,0,612,828,ink)
C.drawImage(cover(),76,350,460,460)
txt(48,513,'TESTJS     /     COURSE NOTES                                       EDITION  0.1','B',11,sea)
txt(46,582,'React unit testing','G',48,cream)
txt(46,639,'with Vitest','G',48,cream)
txt(49,701,'A calculator case study and a separate React lab','A',18,sea)
txt(49,775,'Working edition     /     29 December 2026','A',11,cream)
C.showPage()
def page(sec,title,lead):
    global n,y
    n+=1;rect(0,0,612,828,cream)
    C.bookmarkPage('page'+str(n));C.addOutlineEntry(title,'page'+str(n),level=0)
    txt(46,39,sec.upper(),'B',10,teal);txt(566,39,'COURSE MAP   /   02','B',9,teal,'r');link(2,450,20,120,28)
    rect(46,53,520,1,'#B3C9C4')
    size=min(28,518/fm.stringWidth(title,'G',1))
    txt(45,94,title,'G',size,ink)
    y=block(lead,46,124,515,'A',13.2,18.3,teal)+12
    rect(46,784,520,1,'#B3C9C4');txt(46,805,'TestJS     /     React unit testing with Vitest                                      Working edition 0.1','A',9,muted)
    txt(566,806,str(n).zfill(2),'B',12,ink,'r')
def p(s):
    global y
    y=block(s,46,y+6,517,'A',11.3,15.7)+4
def h(s):
    global y
    y+=18;txt(46,y,s,'B',14,ink);y+=13
def code(label,source):
    global y
    lines=dedent(source).strip('\n').splitlines()
    sz=min(10.6,488/max(fm.stringWidth(l,'M',1) for l in lines))
    if sz<8.5: print('small',n,sz)
    dy=sz*1.23
    height=39+len(lines)*dy
    rect(46,y,520,height,ink);txt(61,y+17,label,'B',9,sea)
    for i,line in enumerate(lines):
        txt(61,y+34+dy*i,line,'M',sz,coral if 'expect(' in line or 'throw new ' in line else cream)
    y+=height+11
def table(widths,rows):
    global y
    for i,row in enumerate(rows):
        lines=[wrap(s,w-18,'B' if j==0 or i==0 else 'A',10.7) for j,(s,w) in enumerate(zip(row,widths))]
        ht=max(map(len,lines))*14+14
        rect(46,y,520,ht,ink if not i else (pale if i%2 else '#F1F1E9'))
        x=46
        for j,ls in enumerate(lines):
            for k,t in enumerate(ls):txt(x+9,y+17+14*k,t,'B' if j==0 or i==0 else 'A',10.7,cream if i==0 else body)
            x+=widths[j]
        y+=ht
    y+=11
def flow(labels):
    global y
    w=(520-24*(len(labels)-1))/len(labels)
    for i,(a,b) in enumerate(labels):
        x=46+i*(w+24);rect(x,y,w,65,ink if i==0 else pale)
        for t,off,font,col in [(a,24,'B',sea if not i else teal),(b,45,'M',cream if not i else ink)]:
            txt(x+w/2,y+off,t,font,min(11.5,(w-10)/fm.stringWidth(t,font,1)),col,'c')
        if i:txt(x-12,y+39,'→','A',17,rust,'c')
    y+=80
def end(s=''):
    print(n,round(y))
    if s:
        if y>695:print('OVER',n,y)
        rect(46,702,520,65,pale);rect(46,702,3,65,teal)
        txt(59,719,'KEY TAKEAWAY','B',9,teal)
        assert block(s,59,737,494,'A',11,14,ink)<=769
    elif y>778:print('OVER',n,y)
    C.showPage()
def read(path):
    if path.startswith('tmp/'):
        filename=path[4:]
        if filename in ('math.test.js', 'calculator.test.js'):
            suite = 'unit' if filename == 'math.test.js' else 'integration'
            return (project/'tests'/suite/filename).read_text(encoding='utf-8')
        src=project/filename if filename=='app.js' else project/'src'/filename
    else:
        src=docs/'lab'/(path+'.example')
    return src.read_text(encoding='utf-8')
def excerpt(s,start,stop=None):
    a=s.index(start);return s[a:s.index(stop,a) if stop else len(s)].rstrip()
math=read('tmp/math.test.js');form=read('tmp/calculator.test.js');ui=read('Calculator.jsx');tests=read('Calculator.test.jsx')


page('Orientation','Course map','How can the same blank input mean zero to a function and an error to a user? Follow that question from JavaScript into React.')
for num,topic,detail in [(3,'01   Test boundaries','A calculator, two contracts and a test oracle'),(5,'02   Vitest fundamentals','Numeric conversion, partitions and matchers'),(8,'03   The DOM and test isolation','Events, fixtures, error recovery and spies'),(11,'04   Coverage as evidence','Two controlled runs and a mutation exercise'),(13,'05   React component tests','State, accessible queries and user actions'),(17,'06   Asynchronous behavior','Pending work, rejection and retry'),(19,'07   Practical assessment','Exercises, worked solutions and review criteria'),(22,'08   Evidence and revisions','References, update procedure and open questions')]:
    rect(46,y,520,1,'#C9DAD3');txt(47,y+20,topic,'B',12,ink);txt(47,y+36,detail,'A',10.7,muted)
    txt(558,y+27,str(num).zfill(2),'B',14,teal,'r');link(num,46,y,520,46);y+=47
h('Learning objectives')
p('By the end, you should be able to choose a test boundary, design cases from a contract, explain why a failing assertion matters, and write a React test that observes a state change. You will also audit a coverage claim by changing one condition in a test run.')
p('Prerequisites include JavaScript modules, arrays, events and promises. The React lab introduces JSX and state. Select a chapter above to jump to it. Each page links back here.')
end()
page('01    /    Test boundaries','One input, two correct answers','The TestJS working tree contains a browser calculator written in plain JavaScript. The companion lab adapts that behavior to a React component.')
h('A contract defines what a caller can rely on')
p('A unit is the behavior you choose to exercise independently. For add(), the caller passes an iterable. For the form, a person submits two fields. Changing the boundary changes the inputs and the correct observation.')
flow([('Raw value',"['   ', 5]"),('Conversion',"Number('   ')"),('Unit result','5')])
flow([('Field values',"'   ' and '5'"),('Validation','trim().length'),('Form result','Empty input error')])
p('The first path reaches Number(), which converts whitespace to zero. The second runs validateStringNotEmpty before conversion. Its error prevents addition, so the user sees “Result: Invalid input - must not be empty.”')
h('What makes the assertion meaningful?')
p('A test oracle is the rule used to judge the result. In a requirements test, that rule comes from a stated behavior. A characterization test records what the code does today. The second is useful during refactoring, even while the team is deciding whether to keep that behavior.')
p('The test for add([null, 5]) records a language conversion. It gives no reason to accept missing user input in a form.')
end('Write down who calls the code and what they can observe before choosing an expected result.')
page('01    /    Test boundaries','The path from a form to a sum','A test can fail at several points before arithmetic begins. The module boundaries tell you where to investigate.')
flow([('index.html','num1, num2'),('app.js','FormData'),('parser.js','extractNumbers'),('Raw pair','[str, str]')])
flow([('validation.js','trim'),('numbers.js','+value'),('validation.js','isNaN'),('math.js','add')])
p('On submission, app.js cancels the default action. It reads both fields, validates each string, converts it and validates the number. Success and caught errors converge at output.textContent. The parser reads by name, so DOM order should not change the pair.')
table([104,193,223],[('Boundary','Question','Evidence and limitation'),('Function','Does a numeric string contribute a number?','A return value locates a math error. It says nothing about event wiring.'),('DOM integration','Does a corrected submission replace the previous error?','One jsdom form, real helpers and two events exercise the listener.'),('React component','Can a user find the controls and see the updated status?','The separate lab renders JSX and exercises React state through the DOM.'),('Browser journey','Does keyboard navigation work in a shipped build?','A future browser test can check focus and native submission behavior.')])
h('A diagnostic example')
p('If the math test passes and the form stays blank, check the selected form and the listener before changing the sum. A smaller test localizes a failure only within its own boundary.')
end('Choose the smallest boundary that can expose the suspected defect. Use a second level when the risk lies in the connection between modules.')
page('02    /    Vitest fundamentals','An assertion needs a reason','Read the production function, predict a result, then write the test. The expected value should have a justification independent of the implementation.')
code('PROJECT    /    src/math.js',read('tmp/math.js'))
code('PROJECT    /    src/math.test.js',excerpt(math,"it('should convert",'it.each'))
h('Arrange, act and assert')
p('Arrange a mixed array so that implicit string concatenation becomes observable. Act once by calling add. Assert the numeric total 9. The matcher toBe distinguishes the number from a string containing the same digits.')
h('Which defect would this catch?')
p('Remove Number() in a thought experiment. The accumulator starts at 0. Adding the first string produces "02", then "023", then "0234". A suite of integer-only examples could miss that change. The mixed example distinguishes the two implementations.')
p('The project also computes an expectation with reduce. For three small values, a literal total is easier to audit.')
end('A test is informative when a plausible incorrect implementation would fail it for a reason you can explain.')
page('02    /    Vitest fundamentals','How to choose input cases','Equivalence partitioning groups inputs that should follow the same rule. Boundary analysis then asks where that rule changes.')
code('PROJECT    /    src/math.test.js, first parameter table',excerpt(math,'it.each([',"\n\nit.each"))
p('Vitest expands each row into a separate case. The first value replaces %s in the test name. The underscore marks the unused label in the callback. A failure identifies the input class that broke.')
table([139,161,220],[('Partition','Example','Why it matters'),('Cardinality','[], [42], [2, 3]','Zero iterations, one iteration and repeated accumulation.'),('Value conversion','[null, 5] and [true, 5]','Number(null) is 0. Number(true) is 1. Treat both as observed behavior.'),('Invalid element','[undefined, 5]','NaN propagates through addition.'),('Invalid container','null or omitted argument','The loop cannot obtain an iterator. The call throws before returning.')])
p('The large-array case checks a particular sum for 10,000 ones. A timing claim would require a separate benchmark with controlled conditions.')
end('Each row should stand for a distinct risk. Adding more rows from the same partition can inflate test counts without improving fault detection.')
page('02    /    Vitest fundamentals','What does equality mean?','An assertion encodes the kind of agreement the contract requires. A numeric approximation and an exact display string answer different questions.')
code('PROJECT    /    src/math.test.js',excerpt(math,"it('should handle floating", "it('should convert"))
p('JavaScript represents these fractions approximately. The sum is 0.30000000000000004. The matcher allows a small difference at five decimal places. It leaves the returned number unchanged. A product rule about showing “0.30” needs its own formatting test.')
table([130,189,201],[('Matcher','Use in TestJS','Common mistake'),('toBe(9)','Exact numeric result','Accepting the text "9" by converting the result again.'),('toEqual([...])','Array values and order','Comparing independent arrays by identity.'),('toBeNaN()','Invalid numeric conversion','Writing value === NaN, which never succeeds.'),('toThrow(TypeError)','Failure of add(null)','Evaluating add(null) before expect gets the callback.')])
code('PROJECT    /    src/math.test.js',excerpt(math,"it('throws a TypeError when the array","it('throws a TypeError when called"))
p('An empty array returns zero. An omitted argument fails at iteration.')
end('Use exact equality for exact contracts. Set a tolerance only when you can defend it, and test the displayed representation separately.')

page('03    /    The DOM and test isolation','A listener needs a live form','The calculator attaches its listener as soon as app.js loads. The test must create the form before importing that module.')
code('PROJECT    /    src/calculator.test.js',excerpt(form,'// @vitest', 'function submit'))
p('The environment directive supplies a DOM in Node. The raw HTML import reads the actual template as text. Parsing the body gives the test the same field names as the application. This fixture is the starting environment for a test.')
h('Why the order matters')
flow([('Restore spies','restoreAllMocks'),('Clear cache','resetModules'),('Build fixture','innerHTML'),('Attach listener','import()')])
p('Replacing the body discards the old nodes. A cached import could leave the listener attached to a detached form. Resetting the module registry permits the next dynamic import to run the top-level DOM queries again. Static imports already evaluated in the test file stay bound.')
p('Restoring spies and resetting modules solve different problems. A spy changes a function. A module cache controls whether setup runs again. Neither operation creates fresh DOM nodes.')
h('A cheaper alternative for future code')
p('An explicit mount(form, output) function could bind a listener and return a teardown function. Tests could use a fresh form directly. This is a proposed refactor, outside the measured code.')
end('Make test isolation match the lifetime of the thing under test. Here the listener belongs to a particular form node.')
page('03    /    The DOM and test isolation','Correction is a sequence','A test that starts with clean fields cannot show that a stale error disappears. Reuse one mounted form across both submissions.')
code('PROJECT    /    src/calculator.test.js',excerpt(form,'function submit','it.each'))
code('PROJECT    /    src/calculator.test.js',excerpt(form,"it('replaces", '// The current'))
p('A cancelable event lets the handler prevent default submission. The helper verifies cancellation before reading the output. If a future edit removes preventDefault(), a correct sum alone will no longer make this test pass.')
h('What this test leaves open')
p('Assigning value and dispatching submit bypass typing, focus changes and button activation. This is appropriate for the listener contract. A disconnected button might still escape detection. The React lab uses user-event to exercise a fuller interaction.')
p('Try a defect where the error stays visible after successful addition. The first expectation still passes. The second catches stale content because it runs in the same fixture.')
end('Test transitions when history matters. Reset the fixture between independent tests, then keep it alive across the actions of one scenario.')
page('03    /    The DOM and test isolation','What the legacy tests prove','Two output branches respond to special strings. The current validators use different messages. A spy supplies the missing condition for one call.')
code('PROJECT    /    app.js, output formatting',excerpt(read('tmp/app.js'),'  if (result ===','  output.textContent'))
code('PROJECT    /    src/calculator.test.js',excerpt(form,'it.each([\n  [\'invalid\''))
h('Trace the second submission')
p('The first submission writes a real result. The test replaces add for one invocation. When that call throws, the handler reads error.message. The special “invalid” message selects custom copy. The “no-calc” message leaves resultText empty, clearing the previous result.')
p('A spy can observe calls to an existing method. Here mockImplementationOnce also makes it a stub, a substitute with controlled behavior. The test can show how the formatter responds without demonstrating that ordinary form inputs generate either status.')
h('Design review')
p('Ask who can produce these strings. If no caller needs them, review the branches with the team before maintaining extra tests or deleting behavior.')
end('Record what a test double supplies. An injected error can establish handling for a condition while leaving its real-world origin unresolved.')
page('04    /    Coverage as evidence','How to read the coverage report','The full local run passed 38 cases in five files. A second run kept the source and coverage configuration fixed and skipped only the two legacy status tests.')
table([180,157,183],[('V8 metric','All 38 cases','36 run, 2 skipped'),('Statements','34 / 34    (100%)','33 / 34    (97.05%)'),('Branches','8 / 8    (100%)','6 / 8    (75%)'),('Functions','6 / 6    (100%)','6 / 6    (100%)'),('Lines','34 / 34    (100%)','33 / 34    (97.05%)'),('app.js branches','4 / 4    (100%)','2 / 4    (50%)')])
p('Statements count executed instructions in the report. Lines count source lines with measured code. Function coverage asks whether a function ran. Branch coverage counts outcomes that the coverage provider recognizes. Each percentage uses its own denominator.')
h('Where did the two outcomes go?')
p('Both validator conditions still run in both directions. The missing outcomes are in app.js. The special assignment on line 35 no longer runs. The branch that skips the normal prefix has no separate statement, so missing two outcomes costs only one covered line.')
h('What 100% means for add()')
p('The math-only run passed 22 cases. V8 lists four statements, one function and zero measured branches in math.js. The displayed branch score of 100% has an empty denominator. It cannot tell us whether the loop saw an empty array.')
p('Scope includes app.js and src/**/*.js, excluding test, spec and vitest suffixes. The HTML, React lab and real-browser behavior sit outside these figures.')
end('Report the file set, counts and execution conditions with the percentage. Full branch coverage can include states introduced solely by test doubles.')
page('04    /    Coverage as evidence','A small experiment in fault detection','Mutation testing asks whether an assertion would fail after a deliberate, plausible change. Work on a disposable copy if you run this exercise.')
code('THOUGHT EXPERIMENT    /    alternative accumulator lines',"""sum += Number(number);  // original
sum += number;          // mutant A
sum -= Number(number);  // mutant B""")
table([160,142,218],[('Input','Expected','Predicted observation'),('[1, 2, 3]','6','A still returns 6. B returns -6.'),("['2', '3', 4]",'9','A returns "0234". B returns -9.'),('[]','0','Both return 0 because the loop never runs.')])
p('A test kills a mutant when it passes on the original and fails on the changed behavior. A surviving mutant can reveal a missing input, a weak assertion or an equivalent change. The rows above are predictions. This edition reports no automated mutation score.')
h('Reproduce the coverage comparison in WSL')
code('PROJECT ROOT    /    run in Bash with dependencies installed',r"""runner=node_modules/vitest/vitest.mjs
node "$runner" run --coverage --coverage.reporter=text
node "$runner" run --coverage --coverage.reporter=text \
  -t '^(?!handles the legacy)'
node "$runner" run src/math.test.js --coverage \
  --coverage.include=src/math.js""")
p('Confirm the middle run skips exactly two cases. The expression depends on their names. The default npm test command targets Jest, so these commands call Vitest directly.')
end('A coverage gap points to a place to investigate. A surviving fault points to a behavior that your current observations may miss.')

page('05    /    React component tests','A separate React calculator','The lab reuses TestJS arithmetic and validation. React now owns the rendered result. This example lives alongside the course and has its own test command.')
h('Three ideas to carry into React')
p('JSX describes the elements a component returns. Props let its caller provide dependencies. State stores information between renders. Here the calculate prop defaults to add. The message and busy state values determine the status text and whether the button accepts another submission.')
flow([('User action','click'),('Handler','submit'),('State update','setMessage'),('Render','role="status"')])
p('Each render sees a snapshot of state. A setter schedules an update. Reading the old variable in the same handler can still give the previous value. A component test can instead observe what the next render gives the user.')
table([139,172,209],[('Concern','TestJS application','React teaching example'),('Form setup','Module binds a listener at import time.','render mounts a fresh component per case.'),('Validation error','Result prefix plus the error message.','Status contains the error message alone.'),('Successful sum','Synchronous add call.','await accepts a value or a promise.'),('Pending work','No pending state.','Button disables while a promise is unsettled.')])
code('REACT LAB    /    Calculator.jsx, props and state',excerpt(ui,'export function Calculator','  async function submit'))
end('Keep the arithmetic contract while changing how the view renders. Assert the visible outcome, leaving React free to manage state internally.')
page('05    /    React component tests','Inside the component','The handler reads both fields before awaiting work. The finally block restores the button after success, validation failure or a rejected calculation.')
code('REACT LAB    /    Calculator.jsx, event handler',excerpt(ui,'  async function submit','  return (\n    <form'))
code('REACT LAB    /    Calculator.jsx, visible controls',excerpt(ui,'    <form','  );\n}'))
p('An implicit label wraps each input. A button inside this form submits it. The status region exists from the first render, so a test can keep its reference while the message changes. The lab uses a trusted error message. A real network boundary should translate internal errors into safe user-facing copy.')
end('The contract includes recovery. A test that checks only success can miss a button that stays disabled after an exception.')
page('05    /    React component tests','Choosing the right query','A query names the element the user needs. Its timing and failure behavior tell you which assumption the test makes.')
code('REACT LAB    /    Calculator.test.jsx, setup',excerpt(tests,'// @vitest', "it('adds"))
p('The jsdom directive provides the test document. render mounts the component. screen searches that document. Each setup call creates a user-event session. Explicit cleanup unmounts the rendered tree after each case in this standalone Vitest setup.')
table([126,194,200],[('Single query','When to use it','If there is no match'),('getByRole','A named button is required now.','Throws immediately.'),('getByLabelText','A control has a visible label.','Throws immediately.'),('queryByText','An earlier error should be absent.','Returns null.'),('findByText','A delayed result should appear.','Retries, then rejects at timeout.')])
p('All four expect a unique match. With two calculators, scope a query to one form using within.')
end('Waiting for the status element alone would pass too early. It is present from the start. Wait for the text that marks completion.')
page('05    /    React component tests','Testing recovery in one render','Correcting a field should replace the error with a valid sum. The second input stays in place, just as it would for a person editing the first field.')
code('REACT LAB    /    Calculator.test.jsx',excerpt(tests,"it('recovers", "it('rejects whitespace"))
p('Typing into a populated field can append new characters. Without clear, the next input could be x3. A second render from scratch would lose the retained 2 and hide the transition.')
h('A separate test for the dependency boundary')
code('REACT LAB    /    Calculator.test.jsx',excerpt(tests,"it('rejects whitespace","it('disables"))
p('The negative call assertion matters here because validation must stop the calculation. Checking only the visible error could miss a calculation that still runs with bad data.')
end('Use the same mounted component for a correction. Reach for a spy when whether an operation happened is part of the behavior.')
page('06    /    Asynchronous behavior','Holding a promise open','A fast fake can finish before the test observes a busy state. A controlled promise lets the test decide exactly when the result becomes available.')
code('REACT LAB    /    Calculator.test.jsx',excerpt(tests,"it('disables","it('allows"))
flow([('Ready','enabled'),('After click','Calculating'),('Resolve','resolve(5)'),('Complete','Result: 5')])
h('Why this test is deterministic')
p('Promise.withResolvers() creates a promise and gives the test its resolve and reject functions. The mock returns the pending promise. Once the click finishes, the calculation still cannot complete until the test calls resolve. The disabled assertion therefore has a stable observation point.')
p('The mock also captures the pair, allowing the test to distinguish [2, 3] from two strings. After release, findByText waits for the committed result. Checking the button again detects a missing reset. A fixed delay would couple the test to machine speed.')
p('Exercise 4 adds a second click while the button is disabled to check for duplicate calls.')
end('Control the event that changes state. Await a specific screen change and keep the user action outside any retrying assertion.')
page('06    /    Asynchronous behavior','Failure and retry','A rejection test needs a second action. Showing the error is only part of the requirement if a person must be able to try again.')
code('REACT LAB    /    Calculator.test.jsx',excerpt(tests,"it('allows"))
p('The first call rejects. The second resolves. Both responses settle during the awaited interactions in this run. For a delayed response, wait for the new text.')
h('Common failure modes')
table([159,177,184],[('Symptom','Likely cause','Better check'),('Intermittent old value','An unawaited input action or delayed result.','Await the action. Find the new text if it can arrive later.'),('Passes in isolation','A prior render or spy leaked.','Unmount the tree. Restore the changed method.'),('Green test, wrong UI','Only a mock call count was checked.','Assert the text a user can actually read.'),('Unclear failure','The selector relies on a CSS class.','Query by accessible name or label.')])
end('A reliable failure test distinguishes an observable error from a usable recovery path.')

page('07    /    Practical assessment','Five exercises for the lab','Write a prediction before running each exercise. Explain what would falsify your prediction. The next two pages give worked solutions.')
h('1    /    A missing value and a blank value')
p("Predict the results of add([]), add([' ', 5]), add([undefined, 5]) and add(null). What should a person see after submitting a blank first field with 5 in the second? Identify the responsible module for each result.")
h('2    /    Catch a conversion bug')
p('Suppose someone replaces Number(number) with parseInt(number, 10). Design one case that fails for the new implementation but passes today. Explain why adding another pair of small integers would be less useful.')
h('3    /    Diagnose a coverage change')
p('A teammate skips the two legacy tests and reports that branch coverage fell by 25 percentage points. Reconstruct the numerator and denominator. Which branch outcomes disappeared? Does this establish a regression in the calculation?')
h('4    /    Stop a second submission')
p('Extend the pending React test. Trigger another click while the promise is still pending. Show that only one operation started. Finish the request and verify that the user can submit again.')
h('5    /    Test a keyboard interaction')
p('Use the React lab setup to enter 2 and 3. Press Enter from the second input and check the result. What would a passing jsdom test still leave unanswered about the real browser experience?')
h('Self-assessment')
p('Award one point for the correct observation and one for the rationale per exercise. For each missing point, name the untested assumption and add a focused assertion or explanation. Maximum score is 10.')
end()
page('07    /    Worked solutions','Answers for the project tests','A useful solution names the boundary, predicts the exact observation and explains which implementation change it would detect.')
h('1    /    Trace the conversion')
table([150,149,221],[('Expression or action','Observation','Reason'),('add([])','0','No iteration changes the initial value.'),("add([' ', 5])",'5','Number converts a blank string to zero.'),('add([undefined, 5])','NaN','The first conversion produces NaN.'),('add(null)','TypeError','The argument itself is not iterable.'),('Blank and 5 in TestJS','Result: Invalid input - must not be empty.','The first validator throws before conversion. app.js adds the prefix.')])
h('2    /    Distinguish the implementations')
code('PROPOSED TEST    /    insert in src/math.test.js',"""it('preserves fractional numeric strings', () => {
  expect(add(['2.5', '1.25'])).toBe(3.75);
});""")
p('Both values have exact binary representations. The mutant produces 2 + 1 = 3. Small integers would survive the change. The existing decimal test also catches truncation for numeric operands.')
h('3    /    Account for the denominator')
p('The full report shows 8/8. Without the two statuses, validation contributes 4/4 and app.js contributes 2/4. The total is 6/8, or 75%. The missing outcomes select the special invalid copy and suppress the normal prefix for no-calc. Only the test selection changed.')
end('A test is stronger when its failure distinguishes between two plausible implementations.')
page('07    /    Worked solutions','Answers for the React lab','These extensions reuse the setup helper and the pending promise from the lab. Keep them separate from the five measured baseline cases.')
h('4    /    Try to submit while busy')
code('PROPOSED EDIT    /    replace the tail after the busy assertions',"""await user.click(button);
expect(calculate).toHaveBeenCalledTimes(1);
pending.resolve(5);
await screen.findByText('Result: 5');
expect(button.disabled).toBe(false);
await user.click(button);
expect(calculate).toHaveBeenCalledTimes(2);""")
p('The click targets the disabled button during the first request. The final click runs after the button becomes usable again. This mock returns the same resolved promise on the final call, so the last observation establishes a second invocation only.')
h('5    /    Submit without clicking')
code('PROPOSED TEST    /    Calculator.test.jsx',"""it('submits from the second field', async () => {
  const { user, first, second } = setup();
  await user.type(first, '2');
  await user.type(second, '3');
  await user.keyboard('{Enter}');
  await screen.findByText('Result: 5');
});""")
p('Typing into the second input gives it focus. Enter exercises implicit submission with a submit button in this form. A browser check should also confirm the actual focus order, visibility of the focus indicator and behavior on the target devices.')
p('If the button becomes “Compute”, which tests fail? Update the helper if the new accessible name reflects a deliberate change.')
end('A simulated interaction helps verify behavior while keeping browser layout and platform questions explicit.')
page('08    /    Evidence and revisions','Run and audit this edition','The project and the teaching lab have separate dependency graphs. The README beside this book provides copyable setup commands and a revision log.')
table([162,110,248],[('TestJS working tree','Passed','Primary purpose'),('src/math.test.js','22','Arithmetic and conversion behavior'),('src/math.vitest.js','2','Mixed signs and an empty array'),('src/inputs.test.js','4','Parsing, conversion and validation'),('src/app.vitest.js','1','Minimal form fixture'),('src/calculator.test.js','9','Template, recovery and legacy responses')])
p('The 38 cases include overlapping examples. They do not establish 38 independent requirements. Git HEAD was 05d797a with local edits to the test suite and configuration. A clean checkout of that commit alone will differ.')
h('Separate React lab')
p('Five cases passed using React and React DOM 19.3.1, React Testing Library 16.3.3, user-event 14.6.15 and Vitest 5.1.2. The lab copies math.js and validation.js from TestJS into a temporary directory. The supplied JSX files are separate from application source.')
p('Both runs used Node 22.22.1 and jsdom 31.0.1. npm warned that jsdom requires a newer patch on Node 22. Use a supported runtime such as Node 22.22.2 or higher within 22.x for a new installation. A passing run does not resolve an engine mismatch.')
h('Test discovery matters')
p('The project include pattern matches .test.js, .spec.js and .vitest.js under src. It omits JSX. If you later integrate React, revisit both discovery and coverage rules. Run the lab separately in the meantime.')
end('Tie every result to a runner, a file scope and a working tree. Keep the React result out of the application coverage total.')
page('08    /    Evidence and revisions','Reading list and next edition','Use these primary references alongside the source excerpts. Select a reference to open it. The code and the measured runs remain the evidence for TestJS behavior.')
for t,url in [('Vitest    /    Assertions and numeric matchers','vitest.dev/api/expect'),('Vitest    /    Spies and module resets','vitest.dev/api/vi'),('Vitest    /    Coverage providers and reporting','vitest.dev/guide/coverage'),('Vitest    /    File discovery','vitest.dev/config/include'),('React    /    State as a snapshot','react.dev/learn/state-as-a-snapshot'),('Testing Library    /    Rendering and cleanup','testing-library.com/docs/react-testing-library/api/'),('Testing Library    /    Query semantics','testing-library.com/docs/queries/about/'),('Testing Library    /    User interactions','testing-library.com/docs/user-event/intro/')]:
    txt(46,y+8,t,'B',11,ink);txt(46,y+22,url,'A',10,teal);C.linkURL('https://'+url,(46,828-y-27,550,828-y+7),relative=0,thickness=0);y+=35
h('Edition 0.1    /    29 December 2026')
p('This first edition records the progression from numeric assertions to parameterized cases, DOM recovery, mock-dependent coverage and a separate React lab. The slides use the same examples. Their notes include source locations and prompts for discussion.')
h('What to investigate next')
p('Decide whether infinite values should count as valid inputs. Check if either legacy status has a real producer. When a project React component exists, compare its actual accessible names, error copy and asynchronous behavior with the lab. Add browser evidence for keyboard and focus behavior.')
h('Update method')
p('Review the working tree and the latest exercises together. Rerun the affected suites. Keep measured examples separate from proposals. Revise both resources in place, record changed evidence and check navigation, notes and animations again.')
end()
C.save()
