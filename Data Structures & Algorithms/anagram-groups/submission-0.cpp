class Solution {
public:

    bool is_anagram(string a, string b){
        if(a.size()!=b.size())
            return false;
        if(a==b)
            return true;
        unordered_map<char, int> map_a;
        unordered_map<char,int> map_b;
        for(size_t i =0; i< a.size();++i){
            if(map_a.find(a[i])==map_a.end())
                map_a[a[i]]=1;
            else
                map_a[a[i]]+=1;
            if(map_b.find(b[i])==map_b.end())
                map_b[b[i]]=1;
            else 
                map_b[b[i]]+=1;
        }
        return map_a==map_b;
    }
    vector<vector<string>> groupAnagrams(vector<string>& strs) {
        vector<bool> verified(strs.size(), false);
        vector<vector<string>> output;
        for(size_t i=0; i<strs.size();++i){
            if(verified[i]==true)
                    continue;
            vector<string> current {strs[i]};
            verified[i]=true;
            for(size_t j=i+1; j<strs.size();++j)
                if(verified[j]==true)
                    continue;
                else if(is_anagram(strs[i],strs[j])){
                    current.push_back(strs[j]);
                    verified[j] = true;
                }
            output.push_back(current);
        }
        return output;
    }
};
