public class Solution {
    public bool IsValid(string s) {
        if(s.Length%2!=0)
        {
            return false;
        }
        var dict = new Dictionary<char,char>{
            ['}']='{',
            [')']='(',
            [']']='[',

        };
        var stack = new Stack<char>();
        foreach(var chr in s)
        {
            if(dict.TryGetValue(chr, out char expectedOutput))
            {
                if(!stack.TryPop(out char actualOutput) || actualOutput != expectedOutput)
                {
                    return false;
                }
            }
            else
            {
                stack.Push(chr);
            }
        }

        return stack.Count == 0;
        
    }
}
