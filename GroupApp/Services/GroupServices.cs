using GroupApp.Models;

namespace GroupApp.Services;

public class GroupService
{
    public List<List<Member>> CreateGroups(List<Member> members, int groupSize = 4)
    {
        var random = new Random();

        var shuffled = members
            .OrderBy(x => random.Next())
            .ToList();

        var groups = new List<List<Member>>();

        for (int i = 0; i < shuffled.Count; i += groupSize)
        {
            groups.Add(shuffled.Skip(i).Take(groupSize).ToList());
        }

        return groups;
    }
}