public class Solution {
    public bool IsValid(string s) {
        if(s.Length%2!=0)
        {
            return false;
        }
        Dictionary<char,char> dict = new Dictionary<char,char>{
            ['}']='{',
            [')']='(',
            [']']='[',

        };

        var stack = new List<char>();
        foreach(var chr in s)
        {
            if(dict.ContainsKey(chr))
            {
              if(stack.Count ==0 || stack[^1] != dict[chr] )
              {
                return false;
              }
              stack.RemoveAt(stack.Count -1);

            }
            else
            {
                stack.Add(chr);
            }
        }

        return stack.Count == 0;
        
    }
}
